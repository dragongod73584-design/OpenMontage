"""Тесты визуальной квоты corporate-falls (GOAL_VISUAL, трек B)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from lib.visual_diversity import (
    VISUAL_MODES,
    VisualDiversityError,
    check_visual_diversity,
    infer_visual_type,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "visual_diversity_check.py"


def _scenes(durations: list[float], scene_type: str = "animation") -> list[dict]:
    scenes, t = [], 0.0
    for i, dur in enumerate(durations, 1):
        scenes.append({
            "id": f"s{i:02d}",
            "type": scene_type,
            "start_seconds": round(t, 3),
            "end_seconds": round(t + dur, 3),
        })
        t += dur
    return scenes


def test_all_charts_fails() -> None:
    scenes = _scenes([10.0] * 10, "diagram")
    report = check_visual_diversity(scenes)
    assert report["passed"] is False
    assert report["unique_types"] == 1
    assert any("типов визуальной подачи" in f for f in report["failures"])
    assert any("diagram" in f and "> 40%" in f for f in report["failures"])


def test_four_types_passes() -> None:
    scenes = _scenes([25.0] * 4)
    mapping = {f"s{i:02d}": mode for i, mode in enumerate(VISUAL_MODES[:4], 1)}
    report = check_visual_diversity(scenes, mapping)
    assert report["passed"] is True
    assert report["unique_types"] == 4
    assert all(share == pytest.approx(0.25) for share in report["shares"].values())


def test_five_types_balanced_passes() -> None:
    scenes = _scenes([20.0] * 5)
    mapping = {f"s{i:02d}": mode for i, mode in enumerate(VISUAL_MODES, 1)}
    report = check_visual_diversity(scenes, mapping)
    assert report["passed"] is True
    assert report["unique_types"] == 5


def test_dominant_type_fails() -> None:
    scenes = _scenes([60.0, 15.0, 15.0, 15.0])
    mapping = {"s01": "diagram", "s02": "kinetic_type", "s03": "comparison", "s04": "abstract_2d"}
    report = check_visual_diversity(scenes, mapping)
    assert report["passed"] is False
    assert any("diagram" in f and "57.1%" in f for f in report["failures"])
    assert not any("типов визуальной подачи" in f for f in report["failures"])


def test_short_video_quota_not_applied() -> None:
    scenes = _scenes([20.0, 20.0, 20.0])
    mapping = {"s01": "diagram", "s02": "kinetic_type", "s03": "diagram"}
    report = check_visual_diversity(scenes, mapping)
    assert report["passed"] is True
    assert report["unique_types"] == 2
    assert any("квота" in w for w in report["warnings"])


def test_boundary_exactly_90s_not_checked() -> None:
    scenes = _scenes([45.0, 45.0])
    mapping = {"s01": "diagram", "s02": "kinetic_type"}
    report = check_visual_diversity(scenes, mapping)
    assert report["passed"] is True


def test_inference_from_scene_type() -> None:
    types = ["text_card", "animation", "diagram", "broll"]
    scenes = _scenes([25.0] * 4)
    for scene, scene_type in zip(scenes, types):
        scene["type"] = scene_type
    report = check_visual_diversity(scenes)
    assert report["passed"] is True
    assert report["unique_types"] == 4
    assert any("тип выведен" in w for w in report["warnings"])


def test_transition_scene_ignored() -> None:
    scenes = _scenes([40.0, 5.0, 40.0, 40.0])
    scenes[1]["type"] = "transition"
    mapping = {"s01": "diagram", "s03": "kinetic_type", "s04": "comparison"}
    report = check_visual_diversity(scenes, mapping)
    assert report["total_seconds"] == pytest.approx(120.0)
    assert report["unique_types"] == 3
    assert report["passed"] is False


def test_unknown_mode_raises() -> None:
    with pytest.raises(VisualDiversityError):
        check_visual_diversity(_scenes([10.0]), {"s01": "motion_graphics"})


def test_infer_unknown_scene_type_raises() -> None:
    with pytest.raises(VisualDiversityError):
        infer_visual_type("hologram")


def test_cli_pass_and_fail(tmp_path: Path) -> None:
    def write(name: str, mapping: dict) -> Path:
        scenes = _scenes([25.0] * len(mapping))
        payload = {"version": "1.0", "scenes": scenes, "metadata": {"visual_types": mapping}}
        path = tmp_path / name
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return path

    good = write("good.json", {"s01": "diagram", "s02": "kinetic_type", "s03": "comparison", "s04": "abstract_2d"})
    bad = write("bad.json", {"s01": "diagram", "s02": "diagram", "s03": "diagram", "s04": "diagram"})

    ok = subprocess.run([sys.executable, str(SCRIPT), "--scene-plan", str(good), "--json"],
                        capture_output=True, text=True)
    assert ok.returncode == 0, ok.stderr + ok.stdout
    assert json.loads(ok.stdout)["passed"] is True

    fail = subprocess.run([sys.executable, str(SCRIPT), "--scene-plan", str(bad)],
                          capture_output=True, text=True)
    assert fail.returncode == 1
    assert "FAIL" in fail.stdout
