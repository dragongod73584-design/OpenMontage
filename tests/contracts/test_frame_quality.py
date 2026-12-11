"""Тесты lib/frame_quality.py: разрешение, размытие, контакт-лист, эпоха, достоверность."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from lib.frame_quality import (
    CONTACT_SHEET_FRAMES,
    MIN_SOURCE_HEIGHT,
    MIN_SOURCE_WIDTH,
    era_check,
    make_contact_sheet,
    probe_media,
    quality_check,
    resolution_check,
    subject_fidelity_check,
)


def _video(path: Path, seconds: float = 3.0, size: str = "1280x720") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
         f"testsrc2=duration={seconds}:size={size}:rate=24",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", str(path)],
        capture_output=True, check=True, timeout=120,
    )


class TestResolution:
    def test_1080p_source_ok(self):
        assert resolution_check(1920, 1080)["ok"] is True

    def test_720p_source_ok(self):  # 1.5x upscale allowed
        assert resolution_check(MIN_SOURCE_WIDTH, MIN_SOURCE_HEIGHT)["ok"] is True

    def test_small_source_fails(self):
        result = resolution_check(640, 360)
        assert result["ok"] is False
        assert result["reasons"]

    def test_weird_aspect_fails(self):
        assert resolution_check(1280, 500)["ok"] is False


class TestQuality:
    def test_probe_and_quality_ok(self, tmp_path):
        video = tmp_path / "v.mp4"
        _video(video)
        info = probe_media(video)
        assert info["width"] == 1280 and info["height"] == 720
        assert info["duration"] > 2.0
        q = quality_check(video, workdir=tmp_path / "work")
        assert q["duration_ok"] is True
        assert q["frames_checked"] == 3
        assert q["blur_ok"] is True, q["blur_scores"]

    def test_blurry_video_fails(self, tmp_path):
        video = tmp_path / "v.mp4"
        _video(video)
        blurred = tmp_path / "blur.mp4"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", "boxblur=25:5", str(blurred)],
            capture_output=True, check=True, timeout=120,
        )
        q = quality_check(blurred, workdir=tmp_path / "work2")
        assert q["blur_ok"] is False

    def test_too_short_fails(self, tmp_path):
        video = tmp_path / "short.mp4"
        _video(video, seconds=0.3)
        q = quality_check(video, workdir=tmp_path / "work3")
        assert q["duration_ok"] is False


class TestContactSheet:
    def test_contact_sheet_has_3_to_5_frames(self, tmp_path):
        video = tmp_path / "v.mp4"
        _video(video, seconds=5.0)
        sheet = make_contact_sheet(video, tmp_path / "sheet.jpg")
        assert sheet.exists()
        assert 3 <= CONTACT_SHEET_FRAMES <= 5
        from PIL import Image

        with Image.open(sheet) as img:
            # 5 кадров в ряд по 320px
            assert img.width >= 320 * 3


class TestEraAndSubject:
    def test_archive_without_era_fails(self):
        result = era_check({"visual_type": "archive_photo"})
        assert result["ok"] is False

    def test_archive_with_era_ok(self):
        assert era_check({"visual_type": "archive_photo", "era": "1992"})["ok"] is True

    def test_subject_supported_by_source_tags(self):
        result = subject_fidelity_check("Sears department store", "Sears store closing footage")
        assert result["ok"] is True
        assert "sears" in result["overlap"]

    def test_subject_not_supported_fails(self):
        result = subject_fidelity_check("Sears headquarters", "generic city traffic footage")
        assert result["ok"] is False
        assert result["reason"]
