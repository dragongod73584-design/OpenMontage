"""Shot list model for the business-documentary pipeline.

Загружает и валидирует shot_list-артефакт (per-phrase visual plan), считает
покрытие фраз и ожидаемую долю реального видео.

Схема: ``schemas/artifacts/shot_list.schema.json``.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "schemas" / "artifacts" / "shot_list.schema.json"

VISUAL_TYPES = {"real_video", "archive_photo", "document", "2d_animation", "chart"}
REAL_VIDEO_TYPES = {"real_video"}


class ShotListError(Exception):
    """Ошибка загрузки/валидации shot list."""


def load_schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def load_shot_list(path: str | Path) -> dict[str, Any]:
    """Загружает shot list из JSON или YAML."""
    path = Path(path)
    if not path.is_file():
        raise ShotListError(f"shot list не найден: {path}")
    try:
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() in (".yaml", ".yml"):
            import yaml

            data = yaml.safe_load(text)
        else:
            data = json.loads(text)
    except Exception as exc:  # noqa: BLE001
        raise ShotListError(f"не удалось прочитать {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ShotListError(f"{path}: ожидался объект")
    return data


def validate_shot_list(data: dict[str, Any]) -> None:
    """Валидирует shot list по схеме и по бизнес-правилам.

    Бросает ShotListError со списком проблем.
    """
    try:
        import jsonschema
    except ImportError as exc:  # pragma: no cover
        raise ShotListError("jsonschema не установлен") from exc

    problems: list[str] = []
    try:
        jsonschema.validate(instance=data, schema=load_schema())
    except jsonschema.ValidationError as exc:
        path = "$" + "".join(f".{p}" for p in exc.absolute_path)
        problems.append(f"схема: {path}: {exc.message}")

    beats = data.get("beats") or []
    seen: set[str] = set()
    for beat in beats:
        if not isinstance(beat, dict):
            continue
        bid = beat.get("beat_id", "?")
        if bid in seen:
            problems.append(f"дубликат beat_id: {bid}")
        seen.add(bid)
        start, end = beat.get("start"), beat.get("end")
        if isinstance(start, (int, float)) and isinstance(end, (int, float)) and end <= start:
            problems.append(f"{bid}: end <= start ({start} -> {end})")
        if beat.get("visual_type") == "2d_animation" and not beat.get("shot"):
            problems.append(f"{bid}: 2d_animation без описания, что объясняет")
        if beat.get("gap") and not beat.get("gap_note"):
            problems.append(f"{bid}: gap без gap_note")

    if problems:
        raise ShotListError("; ".join(problems))


def _duration(beat: dict[str, Any]) -> float:
    start, end = beat.get("start"), beat.get("end")
    if isinstance(start, (int, float)) and isinstance(end, (int, float)) and end > start:
        return float(end - start)
    return 0.0


def real_footage_share(data: dict[str, Any]) -> float:
    """Доля хронометража под real_video (по длительностям битов)."""
    total = 0.0
    real = 0.0
    for beat in data.get("beats") or []:
        dur = _duration(beat)
        if dur <= 0:
            continue
        total += dur
        if beat.get("visual_type") in REAL_VIDEO_TYPES:
            real += dur
    if total <= 0:
        return 0.0
    return real / total


def coverage_report(data: dict[str, Any], script_sections: list[str] | None = None) -> dict[str, Any]:
    """Отчёт: число битов, gaps, доля real_video, покрытие секций сценария."""
    beats = data.get("beats") or []
    visual_counts: dict[str, int] = {}
    for beat in beats:
        vt = str(beat.get("visual_type", "?"))
        visual_counts[vt] = visual_counts.get(vt, 0) + 1
    covered = {str(b.get("section_id") or b.get("beat_id", "")).split("-")[0] for b in beats}
    missing = [s for s in (script_sections or []) if s not in covered]
    share = real_footage_share(data)
    target = float((data.get("metadata") or {}).get("real_footage_target", 0.65) or 0.65)
    return {
        "beats": len(beats),
        "gaps": sum(1 for b in beats if b.get("gap")),
        "visual_types": visual_counts,
        "real_footage_share": round(share, 3),
        "real_footage_target": target,
        "real_footage_ok": abs(share - target) <= 0.15,
        "missing_sections": missing,
        "ok": not missing,
    }
