"""Визуальная квота ниши corporate-falls: типы подачи и их доли хронометража.

Правило (GOAL_VISUAL, трек B): для видео длиннее 90 секунд нужно минимум
4 разных типа визуальной подачи; один тип не может занимать больше 40%
хронометража.

Классификация берётся из `metadata.visual_types` артефакта (scene id -> тип).
Если для сцены классификации нет, тип выводится из `scene.type` и помечается
как inferred. Сцены-переходы (`transition`) не учитываются.
"""

from __future__ import annotations

from collections import OrderedDict
from typing import Any, Iterable

VISUAL_MODES: tuple[str, ...] = (
    "diagram",
    "abstract_2d",
    "kinetic_type",
    "comparison",
    "archival",
)

MODE_LABELS_RU: dict[str, str] = {
    "diagram": "диаграмма/график",
    "abstract_2d": "абстрактная 2D-сцена/метафора",
    "kinetic_type": "кинетическая типографика",
    "comparison": "сравнительная раскладка (было/стало)",
    "archival": "нейтральная архивная атмосферная съёмка",
}

# Маппинг канонических типов сцен OpenMontage на визуальные типы ниши.
_SCENE_TYPE_FALLBACK: dict[str, str] = {
    "diagram": "diagram",
    "text_card": "kinetic_type",
    "animation": "abstract_2d",
    "generated": "abstract_2d",
    "character_scene": "abstract_2d",
    "broll": "archival",
    "talking_head": "archival",
    "screen_recording": "diagram",
    "transition": "",  # не учитывается
}


class VisualDiversityError(ValueError):
    """Некорректный вход для проверки визуального разнообразия."""


def infer_visual_type(scene_type: str | None) -> str | None:
    """Выводит визуальный тип из канонического `scene.type` (или None)."""
    if not scene_type:
        return None
    mode = _SCENE_TYPE_FALLBACK.get(scene_type)
    if mode is None:
        raise VisualDiversityError(f"Неизвестный тип сцены: {scene_type!r}")
    return mode or None


def classify_scenes(
    scenes: Iterable[dict[str, Any]],
    visual_types: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Возвращает список сцен с длительностью, типом и флагом inferred."""
    visual_types = visual_types or {}
    out: list[dict[str, Any]] = []
    for scene in scenes:
        if not isinstance(scene, dict):
            raise VisualDiversityError("Каждая сцена должна быть объектом")
        sid = scene.get("id")
        start = scene.get("start_seconds")
        end = scene.get("end_seconds")
        if not sid or not isinstance(start, (int, float)) or not isinstance(end, (int, float)):
            raise VisualDiversityError(f"Сцена без id/start_seconds/end_seconds: {scene!r}")
        duration = float(end) - float(start)
        if duration <= 0:
            raise VisualDiversityError(f"Сцена {sid}: длительность должна быть > 0")
        mode = visual_types.get(sid)
        inferred = False
        if not mode:
            mode = infer_visual_type(scene.get("type"))
            inferred = True
        if mode is None:
            continue  # переход или другой невизуальный сегмент
        if mode not in VISUAL_MODES:
            raise VisualDiversityError(
                f"Сцена {sid}: неизвестный визуальный тип {mode!r}. "
                f"Допустимые: {', '.join(VISUAL_MODES)}"
            )
        out.append({
            "scene_id": sid,
            "mode": mode,
            "duration_seconds": round(duration, 3),
            "inferred": inferred,
        })
    return out


def check_visual_diversity(
    scenes: Iterable[dict[str, Any]],
    visual_types: dict[str, str] | None = None,
    *,
    min_types: int = 4,
    max_share: float = 0.40,
    threshold_seconds: float = 90.0,
) -> dict[str, Any]:
    """Проверяет квоту. Возвращает отчёт dict с `passed` и причинами."""
    if min_types < 1:
        raise VisualDiversityError("min_types должен быть >= 1")
    if not 0 < max_share <= 1:
        raise VisualDiversityError("max_share должен быть в (0, 1]")
    classified = classify_scenes(scenes, visual_types)
    total = round(sum(c["duration_seconds"] for c in classified), 3)
    if total <= 0:
        raise VisualDiversityError("Нет визуальных сцен с положительной длительностью")

    counts: OrderedDict[str, float] = OrderedDict((m, 0.0) for m in VISUAL_MODES)
    for c in classified:
        counts[c["mode"]] = round(counts[c["mode"]] + c["duration_seconds"], 3)
    shares = {m: counts[m] / total for m in VISUAL_MODES}
    used = [m for m in VISUAL_MODES if counts[m] > 0]

    failures: list[str] = []
    warnings: list[str] = []
    if total > threshold_seconds:
        if len(used) < min_types:
            failures.append(
                f"типов визуальной подачи {len(used)} < {min_types} на видео "
                f"{total:.1f} с (> {threshold_seconds:.0f} с)"
            )
        for mode in used:
            if shares[mode] > max_share + 1e-9:
                failures.append(
                    f"{mode} занимает {shares[mode] * 100:.1f}% > "
                    f"{max_share * 100:.0f}% хронометража"
                )
    else:
        warnings.append(
            f"видео {total:.1f} с <= {threshold_seconds:.0f} с: квота из {min_types} типов "
            "не применяется"
        )
    inferred_ids = [c["scene_id"] for c in classified if c["inferred"]]
    if inferred_ids:
        warnings.append(
            "тип выведен из scene.type (нет записи в metadata.visual_types): "
            + ", ".join(inferred_ids)
        )

    return {
        "passed": not failures,
        "total_seconds": total,
        "threshold_seconds": threshold_seconds,
        "min_types": min_types,
        "max_share": max_share,
        "unique_types": len(used),
        "counts_seconds": {m: counts[m] for m in used},
        "shares": {m: round(shares[m], 4) for m in used},
        "failures": failures,
        "warnings": warnings,
        "scenes": classified,
    }


def format_report(report: dict[str, Any]) -> str:
    """Человекочитаемый отчёт."""
    status = "PASS" if report["passed"] else "FAIL"
    lines = [
        f"Visual diversity: {status}",
        f"  хронометраж: {report['total_seconds']:.1f} с "
        f"(порог {report['threshold_seconds']:.0f} с)",
        f"  типов: {report['unique_types']} (нужно >= {report['min_types']})",
    ]
    for mode, seconds in report["counts_seconds"].items():
        share = report["shares"][mode] * 100
        label = MODE_LABELS_RU.get(mode, mode)
        lines.append(f"    {label}: {seconds:.1f} с ({share:.1f}%)")
    for failure in report["failures"]:
        lines.append(f"  ✗ {failure}")
    for warning in report["warnings"]:
        lines.append(f"  ! {warning}")
    return "\n".join(lines)
