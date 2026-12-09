"""Тесты lib/shot_list.py: валидация, покрытие, доля реального видео."""

from __future__ import annotations

import pytest

from lib.shot_list import (
    ShotListError,
    coverage_report,
    real_footage_share,
    validate_shot_list,
)


def _beat(beat_id: str = "b-001", **overrides) -> dict:
    beat = {
        "beat_id": beat_id,
        "phrase": "Sears открыл первый магазин в 1925 году",
        "start": 0.0,
        "end": 6.0,
        "shot": "витрина универмага, архивная хроника",
        "shot_size": "wide",
        "camera": "pan-right",
        "queries": ["department store 1920s", "retail storefront vintage"],
        "sources": ["archive_org", "wikimedia"],
        "visual_type": "real_video",
        "gap": False,
    }
    beat.update(overrides)
    return beat


def _list(*beats: dict) -> dict:
    return {"version": "1.0", "metadata": {"real_footage_target": 0.65}, "beats": list(beats)}


class TestValidate:
    def test_valid(self):
        validate_shot_list(_list(_beat()))

    def test_requires_two_queries(self):
        with pytest.raises(ShotListError):
            validate_shot_list(_list(_beat(queries=["only one"])))

    def test_rejects_bad_visual_type(self):
        with pytest.raises(ShotListError):
            validate_shot_list(_list(_beat(visual_type="hologram")))

    def test_rejects_duplicate_ids(self):
        with pytest.raises(ShotListError):
            validate_shot_list(_list(_beat(), _beat()))

    def test_rejects_end_before_start(self):
        with pytest.raises(ShotListError):
            validate_shot_list(_list(_beat(start=5.0, end=2.0)))

    def test_gap_requires_note(self):
        with pytest.raises(ShotListError):
            validate_shot_list(_list(_beat(gap=True)))

    def test_gap_with_note_ok(self):
        validate_shot_list(_list(_beat(gap=True, gap_note="показать документ из SEC вместо кадра")))


class TestFootageShare:
    def test_share_counts_real_video_duration(self):
        data = _list(
            _beat("b-001", start=0, end=6, visual_type="real_video"),
            _beat("b-002", start=6, end=10, visual_type="chart"),
        )
        assert real_footage_share(data) == pytest.approx(0.6)

    def test_share_zero_without_durations(self):
        assert real_footage_share(_list(_beat(start=None, end=None))) == 0.0


class TestCoverage:
    def test_reports_gaps_and_types(self):
        data = _list(
            _beat("b-001", gap=False),
            _beat("b-002", visual_type="archive_photo", gap=True, gap_note="нет кадра"),
        )
        report = coverage_report(data)
        assert report["beats"] == 2
        assert report["gaps"] == 1
        assert report["visual_types"] == {"real_video": 1, "archive_photo": 1}

    def test_missing_sections(self):
        report = coverage_report(_list(_beat("b-001")), script_sections=["b", "missing"])
        assert "missing" in report["missing_sections"]
        assert report["ok"] is False
