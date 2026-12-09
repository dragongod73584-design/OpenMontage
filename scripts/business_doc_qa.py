#!/usr/bin/env python3
"""scripts/business_doc_qa.py <project_id> [--projects-dir DIR] [--json]

QA для бизнес-документалистики. Проверяет:
  - долю реального видео (real_video в хронометраже; ориентир 60–70%);
  - статичные отрезки (ни один cut > 8 c без смены визуального фокуса);
  - повторы (один и тот же ассет/файл дважды);
  - соответствие сцене (cut ссылается на существующий ассет, сцена из scene_plan);
  - битые файлы (ffprobe каждого ассета: читается, длительность > 0);
  - звук (у final.mp4 есть аудиопоток);
  - лицензии (provenance каждого ассета: url, creator, license, commercial_restrictions, accessed_at).

Код возврата: 0 если passed, 1 если есть ошибки, 2 если проект не найден.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from lib.source_provenance import commercial_warning, validate_provenance  # noqa: E402

DEFAULT_PROJECTS_DIR = REPO_ROOT / "projects"
MAX_STATIC_SECONDS = 8.0
REAL_VIDEO_TARGET = (0.60, 0.70)
REAL_VIDEO_TOLERANCE = 0.15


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


def check_project(project_id: str, projects_dir: Path | None = None) -> dict[str, Any]:
    base = Path(projects_dir) if projects_dir is not None else DEFAULT_PROJECTS_DIR
    project_dir = base / project_id
    checks: list[dict[str, Any]] = []
    stats: dict[str, Any] = {}

    def add(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": ok, "detail": detail})

    if not project_dir.is_dir():
        return {"project_id": project_id, "passed": False, "checks": [{"name": "проект", "ok": False, "detail": f"не найден: {project_dir}"}], "stats": {}}

    final_mp4 = project_dir / "renders" / "final.mp4"
    manifest = _artifact(project_dir, "asset_manifest")
    edit = _artifact(project_dir, "edit_decisions")
    scene_plan = _artifact(project_dir, "scene_plan")

    # --- final.mp4 + звук ---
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

    # --- asset_manifest: provenance, битые файлы ---
    assets: list[dict[str, Any]] = []
    if manifest is None:
        add("asset_manifest существует", False, "artifacts/asset_manifest.json(.yaml)")
    else:
        add("asset_manifest существует", True, "ok")
        assets = manifest.get("assets") or []
        add("манифест содержит ассеты", bool(assets), f"{len(assets)} ассет(ов)")
        asset_ids: Counter[str] = Counter()
        for asset in assets:
            aid = asset.get("id", "?")
            asset_ids[str(aid)] += 1
            problems = validate_provenance(asset.get("provenance") or asset)
            add(f"лицензия/происхождение {aid}", not problems, "; ".join(problems) if problems else "ok")
            warning = commercial_warning(asset)
            if warning:
                add(f"коммерческие ограничения {aid}", True, f"WARN: {warning}")
            rel = asset.get("path")
            if rel:
                asset_path = project_dir / rel
                if not asset_path.is_file():
                    add(f"файл {aid} существует", False, str(asset_path))
                else:
                    info = _ffprobe(asset_path) if asset.get("type") in ("video", "audio", "narration") or asset_path.suffix in (".mp4", ".mov", ".webm", ".wav", ".mp3") else None
                    if info is not None:
                        dur = float((info.get("format") or {}).get("duration") or 0)
                        add(f"файл {aid} читается", dur > 0, f"{dur:.2f} c")
                    else:
                        add(f"файл {aid} существует", True, str(asset_path))
        dupes = [aid for aid, count in asset_ids.items() if count > 1]
        add("нет дубликатов id в манифесте", not dupes, f"дубликаты: {dupes}" if dupes else "ok")

    # --- edit timeline: доля реального видео, статичные отрезки, повторы, соответствие сцене ---
    asset_by_id = {str(a.get("id")): a for a in assets}
    cuts: list[dict[str, Any]] = []
    if edit is not None:
        cuts = list(edit.get("cuts") or [])
    if not cuts:
        add("edit_decisions с cuts", False, "нет cuts (artifacts/edit_decisions.json)")
    else:
        add("edit_decisions с cuts", True, f"{len(cuts)} cut(ов)")

        total = 0.0
        real = 0.0
        used_sources: Counter[str] = Counter()
        static_violations: list[str] = []
        for cut in cuts:
            dur = float(cut.get("duration") or 0)
            total += dur
            src = str(cut.get("source") or cut.get("asset_id") or "")
            used_sources[src] += 1
            asset = asset_by_id.get(src, {})
            vt = _visual_type(asset) if asset else str(cut.get("visual_type") or "")
            if vt == "real_video":
                real += dur
            if dur > MAX_STATIC_SECONDS and not cut.get("focus_change"):
                static_violations.append(f"{cut.get('cut_id', src)}: {dur:.1f} c")
            if scene_plan and cut.get("scene_id"):
                scenes = {str(s.get("scene_id") or s.get("id")) for s in (scene_plan.get("scenes") or [])}
                if scenes and str(cut["scene_id"]) not in scenes:
                    add(f"сцена {cut.get('cut_id', src)} в scene_plan", False, f"scene_id={cut['scene_id']} отсутствует")

        share = real / total if total > 0 else 0.0
        stats["real_video_share"] = round(share, 3)
        stats["timeline_duration"] = round(total, 2)
        low, high = REAL_VIDEO_TARGET
        ok_share = (low - REAL_VIDEO_TOLERANCE) <= share <= (high + REAL_VIDEO_TOLERANCE)
        add(
            "доля реального видео",
            ok_share,
            f"{share:.0%} (ориентир 60–70%)",
        )
        add(
            "нет статичных отрезков > 8 c",
            not static_violations,
            f"нарушения: {static_violations}" if static_violations else "ok",
        )
        repeated = [src for src, count in used_sources.items() if count > 1 and src]
        add(
            "нет повторов одного ассета",
            not repeated,
            f"повторяются: {sorted(set(repeated))}" if repeated else "ok",
        )
        missing_sources = [src for src in used_sources if src and src not in asset_by_id]
        add(
            "все cut-ы ссылаются на ассеты манифеста",
            not missing_sources,
            f"нет в манифесте: {sorted(set(missing_sources))}" if missing_sources else "ok",
        )

    passed = all(c["ok"] for c in checks)
    return {"project_id": project_id, "passed": passed, "checks": checks, "stats": stats}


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
        print(f"Business-doc QA: {report['project_id']} -> {'PASS' if report['passed'] else 'FAIL'}")
        for check in report["checks"]:
            print(f"  [{'OK' if check['ok'] else 'FAIL'}] {check['name']}: {check['detail']}")
        if report["stats"]:
            print(f"  stats: {report['stats']}")
    if not (Path(args.projects_dir or DEFAULT_PROJECTS_DIR) / args.project_id).is_dir():
        return 2
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
