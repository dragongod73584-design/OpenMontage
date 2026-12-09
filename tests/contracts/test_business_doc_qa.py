"""Тесты scripts/business_doc_qa.py на фикстурах.

Каждый тест строит временный проект: ffmpeg-ролик, asset_manifest с provenance,
edit_decisions с cuts. Без сети и ключей.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from scripts.business_doc_qa import check_project  # noqa: E402


def _video(path: Path, seconds: float = 5.0, black: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    src = f"color=c=black:size=320x180:duration={seconds}" if black else f"testsrc2=duration={seconds}:size=320x180:rate=24"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "lavfi", "-i", src,
            "-f", "lavfi", "-i", f"sine=frequency=440:duration={seconds}",
            "-c:v", "libx264", "-c:a", "aac", "-shortest", str(path),
        ],
        capture_output=True, check=True, timeout=120,
    )


def _provenance() -> dict:
    return {
        "url": "https://archive.org/details/test",
        "creator": "Test Archive",
        "license": "Public Domain",
        "commercial_restrictions": "none",
        "accessed_at": "2026-12-09",
    }


def _make_project(base: Path, project_id: str = "doc-test", *, cuts=None, assets=None) -> Path:
    project = base / project_id
    (project / "renders").mkdir(parents=True, exist_ok=True)
    (project / "artifacts").mkdir(parents=True, exist_ok=True)
    _video(project / "renders" / "final.mp4", 5.0)
    _video(project / "assets" / "video" / "clip-1.mp4", 5.0)
    _video(project / "assets" / "video" / "clip-2.mp4", 4.0)

    default_assets = [
        {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
         "source_tool": "direct_clip_search", "provider": "archive_org", "visual_type": "real_video",
         "provenance": _provenance()},
        {"id": "v-2", "type": "video", "path": "assets/video/clip-2.mp4", "scene_id": "s2",
         "source_tool": "direct_clip_search", "provider": "wikimedia", "visual_type": "real_video",
         "provenance": _provenance()},
        {"id": "p-1", "type": "image", "path": "assets/images/photo-1.jpg", "scene_id": "s3",
         "source_tool": "direct_clip_search", "provider": "loc", "visual_type": "archive_photo",
         "provenance": _provenance()},
    ]
    (project / "assets" / "images").mkdir(parents=True, exist_ok=True)
    (project / "assets" / "images" / "photo-1.jpg").write_bytes(b"\xff\xd8\xff\xe0fake-jpeg")
    default_cuts = [
        {"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0.0, "duration": 6.0, "transition": "fade", "reason": "intro"},
        {"cut_id": "c2", "source": "v-2", "scene_id": "s2", "start": 6.0, "duration": 4.0, "transition": "slide", "reason": "body"},
        {"cut_id": "c3", "source": "p-1", "scene_id": "s3", "start": 10.0, "duration": 6.0, "transition": "cut", "reason": "document still"},
    ]

    manifest = {"version": "1.0", "assets": assets if assets is not None else default_assets}
    edit = {"cuts": cuts if cuts is not None else default_cuts, "total_duration_seconds": 10.0}
    (project / "artifacts" / "asset_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (project / "artifacts" / "edit_decisions.json").write_text(json.dumps(edit), encoding="utf-8")
    return project


class TestPass:
    def test_valid_project_passes(self, tmp_path):
        _make_project(tmp_path)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["passed"] is True, [c for c in report["checks"] if not c["ok"]]
        assert 0.6 <= report["stats"]["real_video_share"] <= 0.7


class TestFail:
    def test_only_charts_fails_real_video_share(self, tmp_path):
        assets = [
            {"id": "g-1", "type": "image", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "source_tool": "video_compose", "provider": "openmontage", "visual_type": "chart",
             "provenance": _provenance()},
        ]
        cuts = [{"cut_id": "c1", "source": "g-1", "scene_id": "s1", "duration": 10.0, "reason": "chart"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["passed"] is False
        share = next(c for c in report["checks"] if c["name"] == "доля реального видео")
        assert share["ok"] is False

    def test_repeated_asset_fails(self, tmp_path):
        cuts = [
            {"cut_id": "c1", "source": "v-1", "scene_id": "s1", "duration": 3.0, "reason": "a"},
            {"cut_id": "c2", "source": "v-1", "scene_id": "s1", "duration": 3.0, "reason": "b"},
        ]
        _make_project(tmp_path, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        rep = next(c for c in report["checks"] if c["name"] == "нет повторов одного ассета")
        assert rep["ok"] is False

    def test_static_segment_over_8s_fails(self, tmp_path):
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "duration": 9.0, "reason": "long"}]
        _make_project(tmp_path, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        static = next(c for c in report["checks"] if "статичных" in c["name"])
        assert static["ok"] is False

    def test_static_with_focus_change_ok(self, tmp_path):
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "duration": 9.0, "focus_change": True, "reason": "motion"}]
        _make_project(tmp_path, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        static = next(c for c in report["checks"] if "статичных" in c["name"])
        assert static["ok"] is True

    def test_missing_license_fails(self, tmp_path):
        prov = _provenance()
        prov.pop("license")
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "source_tool": "x", "provider": "archive_org", "visual_type": "real_video", "provenance": prov},
        ]
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "duration": 5.0, "reason": "a"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        lic = next(c for c in report["checks"] if "лицензия" in c["name"])
        assert lic["ok"] is False

    def test_broken_asset_file_fails(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/missing.mp4", "scene_id": "s1",
             "source_tool": "x", "provider": "archive_org", "visual_type": "real_video", "provenance": _provenance()},
        ]
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "duration": 5.0, "reason": "a"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        exists = next(c for c in report["checks"] if c["name"] == "файл v-1 существует")
        assert exists["ok"] is False

    def test_unknown_project(self, tmp_path):
        report = check_project("nope", projects_dir=tmp_path)
        assert report["passed"] is False
