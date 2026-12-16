#!/usr/bin/env python3
"""scripts/business_doc_qa.py <project_id> [--projects-dir DIR] [--json]

QA для бизнес-документалистики (расширенный).

Проверяет:
  - final.mp4: существует, читается ffprobe, есть видео- и аудиопоток;
  - долю реального видео (ориентир 60–70%);
  - статичные отрезки (cut > 8 c без смены фокуса И без реального движения кадров);
  - реальное движение кадров (разница кадров начала/конца отрезка), а не только длительность;
  - повторы/дубли (URL, provider ID, SHA256, perceptual hash); повторное использование
    одного источника только с разными source_in/source_out и объяснением;
  - соответствие сцене: cut ссылается на существующий ассет, scene_id есть в scene_plan;
  - битые файлы каждого ассета;
  - звук (аудиопоток у final.mp4);
  - лицензии: права на уровне файла; неизвестные права БЛОКИРУЮТ публикацию
    (Archive.org не считается автоматически Public Domain);
  - качество кадров: разрешение под 1080p, длительность, кадрирование, размытие,
    эпоха для архивных материалов, предметная достоверность;
  - разнообразие планов и монт��ж (shot_size, source_in/source_out);
  - цветовой QA: не только яркость (luma, насыщенность, гистограмма тона);
  - shot list: валидность и точное соответствие фразам сценария (если есть).

Код возврата: 0 если passed, 1 если есть ошибки, 2 если проект не найден.
"""

from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from lib.asset_dedup import DedupError, dhash, find_duplicates, hamming  # noqa: E402
from lib.frame_quality import (  # noqa: E402
    era_check,
    probe_media,
    quality_check,
    resolution_check,
    subject_fidelity_check,
)
from lib.license_policy import classify_license, publish_rights_gate  # noqa: E402
from lib.source_provenance import commercial_warning, validate_provenance  # noqa: E402

DEFAULT_PROJECTS_DIR = REPO_ROOT / "projects"
MAX_STATIC_SECONDS = 8.0
REAL_VIDEO_TARGET = (0.60, 0.70)
REAL_VIDEO_TOLERANCE = 0.15
MIN_MOTION_DIFF = 0.004  # средняя абсолютная разница кадров (0..1) — «кадр реально движется»

# Цветовой QA (несколько метрик, пороги эвристические и описаны в отчёте).
COLOR_LUMA_STD_WARN = 35.0
COLOR_SAT_STD_WARN = 0.25
COLOR_HIST_DIST_WARN = 0.60


def _load_json(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None


def _load_yaml(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        import yaml

        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def _artifact(project_dir: Path, name: str) -> dict[str, Any] | None:
    for ext, loader in (("json", _load_json), ("yaml", _load_yaml)):
        data = loader(project_dir / "artifacts" / f"{name}.{ext}")
        if data is not None:
            return data
    return None


def _ffprobe(path: Path) -> dict[str, Any] | None:
    try:
        proc = subprocess.run(
            ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
            capture_output=True, text=True, timeout=60, encoding="utf-8", errors="replace",
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    try:
        return json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        return None


def _visual_type(asset: dict[str, Any]) -> str:
    vt = str(asset.get("visual_type") or "").strip()
    if vt:
        return vt
    if asset.get("type") == "video":
        return "real_video"
    return "still"


def _frame_gray(path: Path, at: float) -> Any:
    """Серый кадр 160px шириной как numpy-массив (для motion/color)."""
    import numpy as np
    from PIL import Image

    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{max(at, 0):.2f}", "-i", str(path),
         "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
        capture_output=True, timeout=120,
    )
    if proc.returncode != 0 or not proc.stdout:
        return None
    import io

    with Image.open(io.BytesIO(proc.stdout)) as img:
        gray = img.convert("L")
        ratio = 160 / gray.width
        small = gray.resize((160, max(1, int(gray.height * ratio))))
        return np.asarray(small, dtype=float) / 255.0


def _color_stats(path: Path, at: float) -> dict[str, float] | None:
    """Средние RGB/luma/насыщенность и гистограмма тона для кадра."""
    import io

    import numpy as np
    from PIL import Image

    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{max(at, 0):.2f}", "-i", str(path),
         "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
        capture_output=True, timeout=120,
    )
    if proc.returncode != 0 or not proc.stdout:
        return None
    with Image.open(io.BytesIO(proc.stdout)) as img:
        rgb = np.asarray(img.convert("RGB").resize((64, 36)), dtype=float)
        hsv = np.asarray(img.convert("HSV").resize((64, 36)), dtype=float)
    r, g, b = rgb[..., 0].mean(), rgb[..., 1].mean(), rgb[..., 2].mean()
    luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
    hue_hist = np.histogram(hsv[..., 0], bins=8, range=(0, 255))[0].astype(float)
    hue_hist = hue_hist / (hue_hist.sum() or 1.0)
    return {
        "rgb": [round(float(r)), round(float(g)), round(float(b))],
        "luma": round(float(luma), 1),
        "saturation": round(float(hsv[..., 1].mean() / 255.0), 3),
        "hue_hist": [round(float(v), 3) for v in hue_hist],
    }


def _hist_distance(a: list[float], b: list[float]) -> float:
    """Bhattacharyya-подобное расстояние между гистограммами тона (0..1)."""
    import math

    bc = sum(math.sqrt(x * y) for x, y in zip(a, b))
    return round(1.0 - bc, 3)


def _motion_diff(path: Path, start: float, end: float) -> float | None:
    """Средняя абсолютная разница двух кадров отрезка (0..1). None если не читается."""
    import numpy as np

    span = max(end - start, 0.1)
    a = _frame_gray(path, start + span * 0.2)
    b = _frame_gray(path, start + span * 0.8)
    if a is None or b is None or a.shape != b.shape:
        return None
    return round(float(np.abs(a - b).mean()), 4)


def check_project(project_id: str, projects_dir: Path | None = None) -> dict[str, Any]:
    base = Path(projects_dir) if projects_dir is not None else DEFAULT_PROJECTS_DIR
    project_dir = base / project_id
    checks: list[dict[str, Any]] = []
    stats: dict[str, Any] = {}
    failures: list[str] = []

    def add(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": ok, "detail": detail})
        if not ok:
            failures.append(f"{name}: {detail}")

    if not project_dir.is_dir():
        return {"project_id": project_id, "passed": False, "publish_ready": False,
                "checks": [{"name": "проект", "ok": False, "detail": f"не найден: {project_dir}"}],
                "failures": [f"проект не найден: {project_dir}"], "stats": {}, "error": "project not found"}

    final_mp4 = project_dir / "renders" / "final.mp4"
    manifest = _artifact(project_dir, "asset_manifest")
    edit = _artifact(project_dir, "edit_decisions")
    scene_plan = _artifact(project_dir, "scene_plan")
    shot_list = _artifact(project_dir, "shot_list")
    script = _artifact(project_dir, "script")

    # --- final.mp4: существование, потоки, 1080p ---
    if not final_mp4.is_file():
        add("final.mp4 существует", False, str(final_mp4))
    else:
        info = _ffprobe(final_mp4)
        if info is None:
            add("final.mp4 читается (ffprobe)", False, "ffprobe не смог прочитать файл")
        else:
            add("final.mp4 читается (ffprobe)", True, "ok")
            streams = info.get("streams", [])
            has_video = any(s.get("codec_type") == "video" for s in streams)
            has_audio = any(s.get("codec_type") == "audio" for s in streams)
            add("видеопоток", has_video, "есть" if has_video else "нет")
            add("аудиопоток (звук)", has_audio, "есть" if has_audio else "нет")
            duration = (info.get("format") or {}).get("duration")
            stats["final_duration"] = float(duration) if duration else 0.0
            video_stream = next((s for s in streams if s.get("codec_type") == "video"), {})
            width, height = int(video_stream.get("width") or 0), int(video_stream.get("height") or 0)
            stats["final_resolution"] = f"{width}x{height}"
            # Финальный экспорт обязан быть РОВНО 1920x1080 (отдельно от разрешения исходников).
            add("final ровно 1920x1080", (width, height) == (1920, 1080), f"{width}x{height}")

    # --- asset_manifest: provenance, лицензии, качество кадров, эпоха ---
    assets: list[dict[str, Any]] = []
    if manifest is None:
        add("asset_manifest существует", False, "artifacts/asset_manifest.json(.yaml)")
    else:
        add("asset_manifest существует", True, "ok")
        assets = manifest.get("assets") or []
        add("манифест содержит ассеты", bool(assets), f"{len(assets)} ассет(ов)")
        for asset in assets:
            aid = asset.get("id", "?")
            problems = validate_provenance(asset.get("provenance") or asset)
            add(f"provenance {aid}", not problems, "; ".join(problems) if problems else "ok")
            warning = commercial_warning(asset)
            if warning:
                add(f"коммерческие ограничения {aid}", True, f"WARN: {warning}")
            rel = asset.get("path")
            if not rel:
                add(f"путь {aid}", False, "path не указан")
                continue
            asset_path = project_dir / rel
            if not asset_path.is_file():
                add(f"файл {aid} существует", False, str(asset_path))
                continue
            if asset.get("type") in ("video", "audio", "narration") or asset_path.suffix in (
                ".mp4", ".mov", ".webm", ".wav", ".mp3",
            ):
                try:
                    q = quality_check(asset_path, workdir=project_dir / "work" / "qa" / str(aid))
                except Exception as exc:  # noqa: BLE001
                    add(f"файл {aid} читается", False, f"ошибка анализа: {exc}")
                    continue
                add(f"файл {aid} читается", q["duration"] > 0, f"{q['duration']} c, {q['width']}x{q['height']}")
                add(f"разрешение исходника {aid}", q["resolution"]["ok"],
                    f"{q['width']}x{q['height']} upscale={q['resolution']['upscale_x']}x "
                    f"{q['resolution']['reasons'] or ''}".strip())
                add(f"резкость {aid}", q.get("blur_ok", True),
                    f"blur scores {q.get('blur_scores')}")
            else:
                add(f"файл {aid} существует", True, str(asset_path))

            era = era_check(asset)
            add(f"эпоха {aid}", era["ok"], era["reason"] or "ok")
            claimed = asset.get("claimed_subject") or ""
            tags = asset.get("source_tags") or ""
            if claimed and tags:
                fid = subject_fidelity_check(claimed, tags)
                add(f"предметная достоверность {aid}", fid["ok"], fid["reason"] or f"overlap={fid['overlap']}")

    # --- лицензии: rights-гейт (не единственный источник publish_ready) ---
    rights = publish_rights_gate(assets)
    add("права на публикацию", rights["allowed"], "; ".join(rights["reasons"]) or "все лицензии известны и разрешены")
    gates: dict[str, dict[str, Any]] = {"rights": {"passed": rights["allowed"], "reason": "; ".join(rights["reasons"]) or "ok"}}
    if rights["attribution"]:
        stats["attribution_required"] = rights["attribution"]

    # --- источник-разнообразие: несколько вырезок одного фильма = ОДИН источник ---
    if assets:
        real_assets = [a for a in assets if _visual_type(a) == "real_video"]
        unique_sources = set()
        for asset in real_assets:
            prov = asset.get("provenance") or {}
            key = str(prov.get("url") or "") or f"{asset.get('provider')}:{asset.get('source_id')}"
            unique_sources.add(key)
        stats["unique_real_sources"] = len(unique_sources)
        stats["real_asset_count"] = len(real_assets)
        min_sources = int(((manifest or {}).get("metadata") or {}).get("min_unique_sources", 2))
        add("разнообразие источников", len(unique_sources) >= min_sources,
            f"{len(unique_sources)} уникальных источника на {len(real_assets)} реальных ассетов "
            f"(минимум {min_sources})")

    # --- дубли ---
    if assets:
        try:
            dupes = find_duplicates(assets, project_dir)
        except DedupError as exc:
            add("проверка дублей", False, str(exc))
            dupes = []
        add("нет дублей/повторного использования", not dupes,
            "; ".join(d["detail"] for d in dupes) if dupes else "ok")
        stats["duplicates"] = dupes

    # --- edit timeline: доля real_video, движение, повторы, разнообразие, цвет ---
    asset_by_id = {str(a.get("id")): a for a in assets}
    cuts: list[dict[str, Any]] = list(edit.get("cuts") or []) if edit else []
    if not cuts:
        add("edit_decisions с cuts", False, "нет cuts (artifacts/edit_decisions.json)")
    else:
        add("edit_decisions с cuts", True, f"{len(cuts)} cut(ов)")
        total = real = 0.0
        used_sources: Counter[str] = Counter()
        static_violations: list[str] = []
        motion_failures: list[str] = []
        missing_in_out: list[str] = []
        shot_sizes: list[str] = []
        for cut in cuts:
            dur = float(cut.get("duration") or 0)
            total += dur
            src = str(cut.get("source") or cut.get("asset_id") or "")
            used_sources[src] += 1
            asset = asset_by_id.get(src, {})
            vt = _visual_type(asset) if asset else str(cut.get("visual_type") or "")
            if vt == "real_video":
                real += dur
            size = str(cut.get("shot_size") or asset.get("shot_size") or "")
            if size:
                shot_sizes.append(size)

            if asset and asset.get("type") == "video" and vt == "real_video":
                if cut.get("source_in") is None or cut.get("source_out") is None:
                    missing_in_out.append(cut.get("cut_id", src))
                asset_path = project_dir / str(asset.get("path") or "")
                if asset_path.is_file() and cut.get("source_in") is not None:
                    diff = _motion_diff(asset_path, float(cut["source_in"]), float(cut["source_out"]))
                    if diff is not None and diff < MIN_MOTION_DIFF and not cut.get("focus_change"):
                        motion_failures.append(f"{cut.get('cut_id', src)}: diff={diff}")
            if dur > MAX_STATIC_SECONDS and not cut.get("focus_change"):
                # допускается только если кадр реально движется
                if asset and asset.get("type") == "image" and not cut.get("camera_motion"):
                    static_violations.append(f"{cut.get('cut_id', src)}: {dur:.1f} c без движения")
                elif asset and asset.get("type") == "video":
                    asset_path = project_dir / str(asset.get("path") or "")
                    diff = None
                    if asset_path.is_file() and cut.get("source_in") is not None:
                        diff = _motion_diff(asset_path, float(cut["source_in"]), float(cut["source_out"]))
                    if diff is None or diff < MIN_MOTION_DIFF:
                        static_violations.append(f"{cut.get('cut_id', src)}: {dur:.1f} c статично")
                else:
                    static_violations.append(f"{cut.get('cut_id', src)}: {dur:.1f} c")

            if scene_plan and cut.get("scene_id"):
                scenes = {str(s.get("scene_id") or s.get("id")) for s in (scene_plan.get("scenes") or [])}
                if scenes and str(cut["scene_id"]) not in scenes:
                    add(f"сцена {cut.get('cut_id', src)} в scene_plan", False,
                        f"scene_id={cut['scene_id']} отсутствует")

        share = real / total if total > 0 else 0.0
        stats["real_video_share"] = round(share, 3)
        stats["timeline_duration"] = round(total, 2)
        low, high = REAL_VIDEO_TARGET
        add("доля реального видео", (low - REAL_VIDEO_TOLERANCE) <= share <= (high + REAL_VIDEO_TOLERANCE),
            f"{share:.0%} (ориентир 60–70%)")
        add("нет статичных отрезков > 8 c", not static_violations,
            f"нарушения: {static_violations}" if static_violations else "ok")
        add("реальное движение кадров", not motion_failures,
            f"без движения: {motion_failures}" if motion_failures else "ok")
        add("source_in/source_out записаны", not missing_in_out,
            f"нет у: {missing_in_out}" if missing_in_out else "ok")
        repeated = [src for src, count in used_sources.items() if count > 1 and src]
        add("нет повторов одного ассета", not repeated,
            f"повторяются: {sorted(set(repeated))}" if repeated else "ok")
        missing_sources = [src for src in used_sources if src and src not in asset_by_id]
        add("все cut-ы ссылаются на ассеты манифеста", not missing_sources,
            f"нет в манифесте: {sorted(set(missing_sources))}" if missing_sources else "ok")
        if len(shot_sizes) >= 4:
            distinct = len(set(shot_sizes))
            runs = max(len(list(group)) for _, group in __import__("itertools").groupby(shot_sizes))
            add("разнообразие планов", distinct >= 3 and runs <= 2,
                f"{distinct} разных планов, max серия одного = {runs}")

        # --- цветовой QA: luma + saturation + hue histogram ---
        color_rows = []
        for cut in cuts:
            t = float(cut.get("start") or 0) + float(cut.get("duration") or 0) / 2
            row = _color_stats(final_mp4, t) if final_mp4.is_file() else None
            if row:
                row["cut_id"] = cut.get("cut_id")
                color_rows.append(row)
        if len(color_rows) >= 2:
            lumas = [r["luma"] for r in color_rows]
            sats = [r["saturation"] for r in color_rows]
            hist_dists = []
            skipped_grayscale = 0
            for i in range(len(color_rows) - 1):
                # Тон не определён для ч/б кадров: сравниваем только насыщенные.
                if color_rows[i]["saturation"] < 0.10 or color_rows[i + 1]["saturation"] < 0.10:
                    skipped_grayscale += 1
                    continue
                hist_dists.append(_hist_distance(color_rows[i]["hue_hist"], color_rows[i + 1]["hue_hist"]))
            luma_std = round(statistics.pstdev(lumas), 1)
            sat_std = round(statistics.pstdev(sats), 3)
            max_hist = max(hist_dists) if hist_dists else 0.0
            stats["color"] = {
                "luma_std": luma_std, "sat_std": sat_std,
                "max_adjacent_hist_distance": max_hist,
                "grayscale_pairs_skipped": skipped_grayscale,
                "scenes": [{k: r[k] for k in ("cut_id", "luma", "saturation")} for r in color_rows],
            }
            add("цвет: яркость", luma_std <= COLOR_LUMA_STD_WARN,
                f"luma std={luma_std} (порог {COLOR_LUMA_STD_WARN})")
            add("цвет: насыщенность", sat_std <= COLOR_SAT_STD_WARN,
                f"sat std={sat_std} (порог {COLOR_SAT_STD_WARN})")
            add("цвет: тон между соседними сценами", max_hist <= COLOR_HIST_DIST_WARN,
                f"max hist dist={max_hist} (порог {COLOR_HIST_DIST_WARN}, "
                f"ч/б пар пропущено: {skipped_grayscale})")

    # --- shot list: валидность и точное соответствие сценарию ---
    if shot_list is not None:
        from lib.shot_list import ShotListError, validate_against_script, validate_shot_list

        try:
            validate_shot_list(shot_list)
            add("shot_list валиден", True, "ok")
        except ShotListError as exc:
            add("shot_list валиден", False, str(exc))
        if script:
            sections = script.get("sections") or []
            try:
                validate_against_script(shot_list, sections)
                add("shot_list соответствует сценарию", True, "все фразы покрыты")
            except ShotListError as exc:
                add("shot_list соответствует сценарию", False, str(exc)[:400])

    # --- обязательные гейты CLIP/vision и редакционного утверждения ---
    clip_report = _artifact(project_dir, "clip_vision_report")
    if clip_report is None:
        gates["clip_vision"] = {"passed": False, "reason": "нет artifacts/clip_vision_report.json"}
        add("CLIP/vision гейт", False, "нет отчёта clip_vision_report.json")
    else:
        blocking: list[str] = []
        checked = 0
        for beat in clip_report.get("beats") or []:
            if "vision_checks" not in beat:
                continue
            checked += 1
            verdict = str(beat.get("selected_verdict") or "")
            if verdict in ("mismatch", "ambiguous"):
                blocking.append(f"{beat.get('beat_id')}: {verdict}")
            for check in beat.get("vision_checks") or []:
                if check.get("verdict") in ("mismatch", "ambiguous"):
                    blocking.append(f"{beat.get('beat_id')}/{Path(str(check.get('candidate'))).name}: {check.get('verdict')}")
        blocking = sorted(set(blocking))
        clip_ok = checked > 0 and not blocking
        gates["clip_vision"] = {
            "passed": clip_ok,
            "reason": "ok" if clip_ok else (
                "mismatch/ambiguous блокируют приёмку: " + "; ".join(blocking[:8]) if blocking
                else "vision-проверок нет"
            ),
        }

    approval = _artifact(project_dir, "editorial_approval")
    status = str((approval or {}).get("status") or "awaiting_human")
    editorial_ok = status == "approved"
    gates["editorial"] = {
        "passed": editorial_ok,
        "status": status,
        "reason": "утверждено человеком" if editorial_ok else f"редакционное утверждение: {status}",
    }

    technical_ok = passed = all(c["ok"] for c in checks)
    gates["technical"] = {"passed": technical_ok, "reason": "ok" if technical_ok else f"{len(failures)} проблем"}

    # publish_ready = ВСЕ обязательные гейты (не только лицензии), awaiting_human всегда блокирует.
    publish_ready = (
        gates["technical"]["passed"]
        and gates["rights"]["passed"]
        and gates["clip_vision"]["passed"]
        and gates["editorial"]["passed"]
        and status != "awaiting_human"
    )
    stats["gates"] = gates
    return {
        "project_id": project_id,
        "passed": passed,
        "publish_ready": bool(publish_ready),
        "gates": gates,
        "checks": checks,
        "failures": failures,
        "stats": stats,
        "error": None,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="QA бизнес-документалистики")
    parser.add_argument("project_id")
    parser.add_argument("--projects-dir", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv[1:])

    report = check_project(
        args.project_id,
        projects_dir=Path(args.projects_dir) if args.projects_dir else None,
    )
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Business-doc QA: {report['project_id']} -> "
              f"{'PASS' if report['passed'] else 'FAIL'} "
              f"(publish_ready={'да' if report['publish_ready'] else 'нет'})")
        for check in report["checks"]:
            print(f"  [{'OK' if check['ok'] else 'FAIL'}] {check['name']}: {check['detail']}")
        if report["stats"]:
            brief = {k: v for k, v in report["stats"].items() if k not in ("duplicates", "attribution_required")}
            print(f"  stats: {json.dumps(brief, ensure_ascii=False)[:1200]}")
    if not (Path(args.projects_dir or DEFAULT_PROJECTS_DIR) / args.project_id).is_dir():
        return 2
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
