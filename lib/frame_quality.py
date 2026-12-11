"""Качество кадров для бизнес-документалистики.

Проверки:
  - минимальные требования к разрешению для итогового 1080p;
  - длительность, кадрирование (aspect), размытие (variance of Laplacian);
  - контакт-лист 3–5 кадров на каждого видеокандидата;
  - эпоха и предметная достоверность (не выдавать общие архивные кадры
    за реальные события конкретной компании).
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Any

TARGET_WIDTH = 1920
TARGET_HEIGHT = 1080
# Допустимый апскейл исходников до 1080p: не больше 1.5x по каждой стороне.
MAX_UPSCALE = 1.5
MIN_SOURCE_WIDTH = int(TARGET_WIDTH / MAX_UPSCALE)   # 1280
MIN_SOURCE_HEIGHT = int(TARGET_HEIGHT / MAX_UPSCALE)  # 720
# Порог резкости: variance of Laplacian на grayscale 640px (ниже = размыто).
DEFAULT_BLUR_THRESHOLD = 40.0
CONTACT_SHEET_FRAMES = 5


class FrameQualityError(Exception):
    """Ошибка анализа кадра."""


def _run(cmd: list[str], timeout: int = 120) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                          encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise FrameQualityError(f"{cmd[0]} failed: {(proc.stderr or '')[-300:]}")
    return proc


def probe_media(path: str | Path) -> dict[str, Any]:
    """Ширина, высота, длительность, fps через ffprobe."""
    import json

    proc = _run([
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(path),
    ])
    info = json.loads(proc.stdout or "{}")
    video = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    duration = float((info.get("format") or {}).get("duration") or 0.0)
    fps = 0.0
    rate = str(video.get("avg_frame_rate") or "0/0")
    try:
        num, den = rate.split("/")
        fps = float(num) / float(den) if float(den) else 0.0
    except ValueError:
        pass
    return {
        "width": int(video.get("width") or 0),
        "height": int(video.get("height") or 0),
        "duration": duration,
        "fps": round(fps, 2),
    }


def resolution_check(width: int, height: int) -> dict[str, Any]:
    """Достаточно ли разрешения исходника для финального 1080p."""
    reasons: list[str] = []
    if width < MIN_SOURCE_WIDTH or height < MIN_SOURCE_HEIGHT:
        reasons.append(
            f"исходник {width}x{height} меньше минимума {MIN_SOURCE_WIDTH}x{MIN_SOURCE_HEIGHT} "
            f"(апскейл до 1080p был бы больше {MAX_UPSCALE}x)"
        )
    aspect = (width / height) if height else 0.0
    if aspect and abs(aspect - 16 / 9) > 0.15 and abs(aspect - 9 / 16) > 0.15:
        reasons.append(f"нестандартное кадрирование {width}x{height} (aspect {aspect:.2f})")
    return {
        "ok": not reasons,
        "target": f"{TARGET_WIDTH}x{TARGET_HEIGHT}",
        "upscale_x": round(max(TARGET_WIDTH / width, TARGET_HEIGHT / height), 2) if width and height else None,
        "reasons": reasons,
    }


def extract_frame(path: str | Path, out_path: str | Path, at_seconds: float) -> Path:
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    _run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at_seconds:.2f}", "-i", str(path),
          "-frames:v", "1", str(out)])
    if not out.exists():
        raise FrameQualityError(f"кадр не извлечён: {path} @ {at_seconds}s")
    return out


def blur_score(frame_path: str | Path, *, width: int = 640) -> float:
    """Variance of Laplacian (grayscale). Чем меньше, тем более размыто."""
    import numpy as np
    from PIL import Image

    with Image.open(frame_path) as img:
        gray = img.convert("L")
        ratio = width / gray.width
        resized = gray.resize((width, max(1, int(gray.height * ratio))))
        arr = np.asarray(resized, dtype=np.float64)
    # Лапласиан 3x3 без scipy.
    kernel = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], dtype=np.float64)
    from numpy.lib.stride_tricks import sliding_window_view

    windows = sliding_window_view(arr, (3, 3))
    laplacian = (windows * kernel).sum(axis=(-2, -1))
    return float(laplacian.var())


def make_contact_sheet(
    video_path: str | Path,
    out_path: str | Path,
    *,
    frames: int = CONTACT_SHEET_FRAMES,
) -> Path:
    """Контакт-лист из `frames` (3–5) равномерных кадров видео."""
    frames = max(3, min(5, int(frames)))
    info = probe_media(video_path)
    duration = info["duration"] or 0.1
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    tile = f"tile={frames}x1" if frames != 4 else "tile=4x1"
    _run([
        "ffmpeg", "-y", "-v", "error", "-i", str(video_path),
        "-vf", f"fps={frames / duration:.4f},scale=320:-1,{tile}",
        "-frames:v", "1", str(out),
    ])
    if not out.exists():
        raise FrameQualityError(f"контакт-лист не создан: {video_path}")
    return out


def era_check(asset: dict[str, Any]) -> dict[str, Any]:
    """Эпоха: для архивных ассетов она должна быть указана явно."""
    era = str(asset.get("era") or "").strip()
    visual = str(asset.get("visual_type") or "")
    needs_era = visual in ("archive_photo", "document") or str(asset.get("provider") or "") in (
        "archive_org", "loc", "nara",
    )
    if needs_era and not era:
        return {"ok": False, "reason": "эпоха не указана для архивного материала (era)"}
    return {"ok": True, "reason": ""}


def subject_fidelity_check(
    claimed_subject: str,
    source_tags: str,
    *,
    min_overlap: int = 1,
) -> dict[str, Any]:
    """Предметная достоверность: ключевые слова заявленного субъекта должны
    встречаться в описании источника (source_tags), иначе кадр не доказательство.

    Нельзя выдавать общие архивные кадры за реальные события конкретной компании.
    """
    import re

    def tokens(text: str) -> set[str]:
        words = re.findall(r"[a-zа-яё0-9]+", (text or "").lower())
        return {w for w in words if len(w) > 2}

    subject_tokens = tokens(claimed_subject)
    tag_tokens = tokens(source_tags)
    overlap = subject_tokens & tag_tokens
    ok = len(overlap) >= min_overlap or not subject_tokens
    return {
        "ok": ok,
        "overlap": sorted(overlap),
        "missing": sorted(subject_tokens - tag_tokens),
        "reason": "" if ok else (
            f"кадр не подтверждает субъект {sorted(subject_tokens)}: "
            f"в описании источника нет совпадений (source_tags={source_tags[:120]!r})"
        ),
    }


def quality_check(
    path: str | Path,
    *,
    workdir: str | Path,
    blur_threshold: float = DEFAULT_BLUR_THRESHOLD,
) -> dict[str, Any]:
    """Полная проверка одного медиафайла: разрешение, длительность, размытие, контакт-лист."""
    info = probe_media(path)
    res = resolution_check(info["width"], info["height"])
    work = Path(workdir)
    out: dict[str, Any] = {
        "path": str(path),
        "width": info["width"],
        "height": info["height"],
        "duration": round(info["duration"], 2),
        "fps": info["fps"],
        "resolution": res,
        "frames_checked": 0,
        "blur_scores": [],
    }
    if info["duration"] <= 0.5:
        out["duration_ok"] = False
        out["reasons"] = ["длительность слишком мала"]
        return out
    out["duration_ok"] = True
    scores = []
    for idx, t in enumerate((0.25, 0.5, 0.75)[:3]):
        frame = extract_frame(path, work / f"frame_{idx}.jpg", info["duration"] * t)
        scores.append(round(blur_score(frame), 1))
    out["frames_checked"] = len(scores)
    out["blur_scores"] = scores
    out["blur_ok"] = bool(scores) and max(scores) >= blur_threshold
    if not out["blur_ok"]:
        out.setdefault("reasons", []).append(
            f"кадр размыт: max blur score {max(scores) if scores else 0} < {blur_threshold}"
        )
    return out
