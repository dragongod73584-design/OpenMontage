"""Детекция дублей и повторного использования ассетов.

Разные asset ID не должны обходить проверку: один и тот же файл/источник
определяется по:
  - исходному URL (source_url / original_url / provenance.url)
  - provider ID (provider + source_id)
  - SHA256 содержимого файла
  - perceptual hash (dHash) для визуально одинаковых кадров

Повторное использование разных фрагментов ОДНОГО видео допускается только
если у отрезков разные source_in/source_out и есть объяснение (reuse_reason).
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Iterable

# Порог dHash: 0 = идентичные, <=6 обычно один и тот же кадр/видео.
DEFAULT_PHASH_MAX_DISTANCE = 6


class DedupError(Exception):
    """Ошибка чтения файла для дедупликации."""


def file_sha256(path: str | Path) -> str:
    """SHA256 файла (потоково)."""
    p = Path(path)
    h = hashlib.sha256()
    try:
        with p.open("rb") as fh:
            for chunk in iter(lambda: fh.read(1024 * 1024), b""):
                h.update(chunk)
    except OSError as exc:
        raise DedupError(f"не удалось прочитать {p}: {exc}") from exc
    return h.hexdigest()


def dhash(path: str | Path, hash_size: int = 8) -> str:
    """Difference hash изображения (устойчив к масштабу/кодировке)."""
    from PIL import Image

    try:
        with Image.open(path) as img:
            img = img.convert("L").resize((hash_size + 1, hash_size))
            pixels = list(img.getdata())
    except OSError as exc:
        raise DedupError(f"не удалось открыть изображение {path}: {exc}") from exc
    bits = []
    for row in range(hash_size):
        for col in range(hash_size):
            left = pixels[row * (hash_size + 1) + col]
            right = pixels[row * (hash_size + 1) + col + 1]
            bits.append("1" if left > right else "0")
    return f"{int(''.join(bits), 2):016x}"


def hamming(a: str, b: str) -> int:
    """Расстояние Хэмминга между двумя hex-хэшами."""
    return bin(int(a, 16) ^ int(b, 16)).count("1")


def first_frame(video_path: str | Path, out_path: str | Path) -> Path:
    """Извлекает первый кадр видео в файл (для dHash видео-кандидатов)."""
    import subprocess

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(video_path),
         "-frames:v", "1", str(out)],
        capture_output=True, text=True, timeout=120,
    )
    if proc.returncode != 0 or not out.exists():
        raise DedupError(f"не удалось извлечь кадр из {video_path}: {(proc.stderr or '')[-300:]}")
    return out


def _source_url(asset: dict[str, Any]) -> str:
    provenance = asset.get("provenance") or {}
    return str(
        asset.get("source_url")
        or asset.get("original_url")
        or provenance.get("url")
        or ""
    ).strip()


def _provider_id(asset: dict[str, Any]) -> str:
    provider = str(asset.get("provider") or "").strip()
    source_id = str(asset.get("source_id") or asset.get("provider_id") or "").strip()
    return f"{provider}:{source_id}" if provider and source_id else ""


def find_duplicates(
    assets: Iterable[dict[str, Any]],
    project_dir: str | Path,
    *,
    phash_max_distance: int = DEFAULT_PHASH_MAX_DISTANCE,
) -> list[dict[str, Any]]:
    """Возвращает список нарушений повторного использования.

    Каждое нарушение: {"kind": "same_url"|"same_provider_id"|"same_sha256"|
    "same_phash"|"reuse_conflict", "asset_ids": [...], "detail": str}.
    """
    project = Path(project_dir)
    items = [dict(a) for a in assets if isinstance(a, dict)]
    issues: list[dict[str, Any]] = []

    # 1. URL / provider id: по всем парам (с исключением для документированного reuse).
    def _documented_reuse(a: dict[str, Any], b: dict[str, Any]) -> bool:
        spans_differ = (
            a.get("source_in") is not None and b.get("source_in") is not None
            and (a.get("source_in"), a.get("source_out")) != (b.get("source_in"), b.get("source_out"))
        )
        has_reason = bool(str(a.get("reuse_reason") or b.get("reuse_reason") or "").strip())
        return spans_differ and has_reason

    seen_url: dict[str, dict[str, Any]] = {}
    seen_pid: dict[str, dict[str, Any]] = {}
    for asset in items:
        aid = str(asset.get("id", "?"))
        url = _source_url(asset)
        if url:
            if url in seen_url and seen_url[url].get("id") != aid and not _documented_reuse(seen_url[url], asset):
                issues.append({"kind": "same_url", "asset_ids": [seen_url[url].get("id"), aid],
                               "detail": f"один и тот же исходный URL без документированного reuse: {url}"})
            seen_url.setdefault(url, asset)
        pid = _provider_id(asset)
        if pid:
            if pid in seen_pid and seen_pid[pid].get("id") != aid and not _documented_reuse(seen_pid[pid], asset):
                issues.append({"kind": "same_provider_id", "asset_ids": [seen_pid[pid].get("id"), aid],
                               "detail": f"один и тот же provider ID: {pid}"})
            seen_pid.setdefault(pid, asset)

    # 2. SHA256 / dHash по реальным файлам.
    sha_seen: dict[str, str] = {}
    phash_seen: dict[str, tuple[str, str]] = {}
    for asset in items:
        aid = str(asset.get("id", "?"))
        rel = asset.get("path")
        if not rel:
            continue
        path = project / str(rel)
        if not path.is_file():
            continue
        sha = asset.get("sha256") or file_sha256(path)
        if sha in sha_seen and sha_seen[sha] != aid:
            issues.append({"kind": "same_sha256", "asset_ids": [sha_seen[sha], aid],
                           "detail": f"одинаковое содержимое файла (sha256={sha[:16]}…)"})
        sha_seen.setdefault(sha, aid)

        try:
            ph = asset.get("phash") or dhash(path)
        except DedupError:
            continue
        for other_ph, other_aid in phash_seen.values():
            if hamming(ph, other_ph) <= phash_max_distance and other_aid != aid:
                issues.append({"kind": "same_phash", "asset_ids": [other_aid, aid],
                               "detail": f"визуально одинаковые кадры (dHash dist={hamming(ph, other_ph)})"})
                break
        phash_seen.setdefault(ph, (ph, aid))

    # 3. Повторное использование одного источника: нужны разные in/out + объяснение.
    by_source: dict[str, list[dict[str, Any]]] = {}
    for asset in items:
        key = _source_url(asset) or _provider_id(asset)
        if key:
            by_source.setdefault(key, []).append(asset)
    for key, group in by_source.items():
        if len(group) < 2:
            continue
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a, b = group[i], group[j]
                same_span = (
                    a.get("source_in") == b.get("source_in")
                    and a.get("source_out") == b.get("source_out")
                )
                has_reason = bool(str(a.get("reuse_reason") or b.get("reuse_reason") or "").strip())
                if same_span or not has_reason:
                    issues.append({
                        "kind": "reuse_conflict",
                        "asset_ids": [str(a.get("id")), str(b.get("id"))],
                        "detail": (
                            f"один источник {key} использован дважды: "
                            f"source_in/out {'совпадают' if same_span else 'разные'}, "
                            f"объяснение {'есть' if has_reason else 'ОТСУТСТВУЕТ'}"
                        ),
                    })
    return issues
