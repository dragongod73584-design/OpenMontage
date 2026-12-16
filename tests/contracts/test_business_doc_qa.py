"""Интеграционные тесты scripts/business_doc_qa.py (расширенный QA).

Фикстуры строят временный проект: 1080p final.mp4, asset_manifest с provenance,
edit_decisions с source_in/out, shot list и script. Без сети и ключей.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from scripts.business_doc_qa import check_project  # noqa: E402


def _video(path: Path, seconds: float = 4.0, size: str = "1280x720", static: bool = False,
           pattern: str = "testsrc2", freq: int = 440) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    src = f"color=c=blue:size={size}:duration={seconds}" if static else f"{pattern}=duration={seconds}:size={size}:rate=24"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", src,
         "-f", "lavfi", "-i", f"sine=frequency={freq}:duration={seconds}",
         "-c:v", "libx264", "-c:a", "aac", "-shortest", str(path)],
        capture_output=True, check=True, timeout=180,
    )


def _prov(url: str = "https://commons.wikimedia.org/wiki/File:X.webm", license: str = "CC BY-SA 2.0") -> dict:
    return {"url": url, "creator": "Test Author", "license": license,
            "commercial_restrictions": "attribution required", "accessed_at": "2026-12-11"}


def _make_project(base: Path, project_id: str = "doc-test", *, assets=None, cuts=None) -> Path:
    project = base / project_id
    (project / "renders").mkdir(parents=True, exist_ok=True)
    (project / "artifacts").mkdir(parents=True, exist_ok=True)
    _video(project / "renders" / "final.mp4", 6.0, "1920x1080")
    _video(project / "assets" / "video" / "clip-1.mp4", 5.0)
    _video(project / "assets" / "video" / "clip-2.mp4", 5.0, pattern="testsrc", freq=880)

    default_assets = [
        {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
         "source_tool": "direct_clip_search", "provider": "wikimedia", "source_id": "f-1",
         "visual_type": "real_video", "shot_size": "wide", "provenance": _prov()},
        {"id": "v-2", "type": "video", "path": "assets/video/clip-2.mp4", "scene_id": "s2",
         "source_tool": "direct_clip_search", "provider": "wikimedia", "source_id": "f-2",
         "visual_type": "real_video", "shot_size": "medium",
         "provenance": _prov("https://commons.wikimedia.org/wiki/File:Y.webm")},
    ]
    (project / "assets" / "images").mkdir(parents=True, exist_ok=True)
    (project / "assets" / "images" / "photo.jpg").write_bytes(b"\xff\xd8\xff\xe0fake")
    default_assets.append(
        {"id": "p-1", "type": "image", "path": "assets/images/photo.jpg", "scene_id": "s3",
         "source_tool": "direct_clip_search", "provider": "loc", "source_id": "p-1",
         "visual_type": "archive_photo", "shot_size": "archival", "era": "1940",
         "provenance": _prov("https://www.loc.gov/item/x")})
    default_cuts = [
        {"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0.0, "duration": 3.0,
         "source_in": 0.0, "source_out": 3.0, "shot_size": "wide", "transition": "cut", "reason": "intro"},
        {"cut_id": "c2", "source": "v-2", "scene_id": "s2", "start": 3.0, "duration": 3.0,
         "source_in": 0.0, "source_out": 3.0, "shot_size": "medium", "transition": "slide", "reason": "body"},
        {"cut_id": "c3", "source": "p-1", "scene_id": "s3", "start": 6.0, "duration": 3.0,
         "shot_size": "archival", "camera_motion": "zoom-in", "transition": "fade", "reason": "still"},
    ]
    manifest = {"version": "1.0", "expected_source": "local", "assets": assets if assets is not None else default_assets}
    edit = {"cuts": cuts if cuts is not None else default_cuts, "total_duration_seconds": 6.0}
    (project / "artifacts" / "asset_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (project / "artifacts" / "edit_decisions.json").write_text(json.dumps(edit), encoding="utf-8")
    return project


def _check(report: dict, name: str) -> dict:
    return next(c for c in report["checks"] if c["name"].startswith(name))


def _write_gate_artifacts(project: Path, *, verdict: str = "match", editorial_status: str = "approved") -> None:
    """CLIP/vision отчёт и редакционное утверждение (гейтовые артефакты)."""
    report = {"beats": [{
        "beat_id": "b-001",
        "selected_verdict": verdict,
        "vision_checks": [{"candidate": "frame.jpg", "verdict": verdict}],
    }]}
    (project / "artifacts" / "clip_vision_report.json").write_text(
        json.dumps(report, ensure_ascii=False), encoding="utf-8")
    (project / "artifacts" / "editorial_approval.json").write_text(
        json.dumps({"status": editorial_status, "reviewer": "human"} if editorial_status != "awaiting_human"
                   else {"status": "awaiting_human"}, ensure_ascii=False), encoding="utf-8")


class TestPass:
    def test_valid_project_passes(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["passed"] is True, report["failures"]
        assert report["publish_ready"] is True
        assert 0.6 <= report["stats"]["real_video_share"] <= 0.7


class TestDuplicates:
    def test_same_file_different_id_fails(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "provider": "wikimedia", "source_id": "f-1", "visual_type": "real_video",
             "shot_size": "wide", "provenance": _prov()},
            {"id": "v-copy", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s2",
             "provider": "wikimedia", "source_id": "f-9", "visual_type": "real_video",
             "shot_size": "medium", "provenance": _prov("https://example.com/other")},
        ]
        cuts = [
            {"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 2, "source_in": 0, "source_out": 2, "reason": "a"},
            {"cut_id": "c2", "source": "v-copy", "scene_id": "s2", "start": 2, "duration": 2, "source_in": 0, "source_out": 2, "reason": "b"},
        ]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        dup = _check(report, "нет дублей")
        assert dup["ok"] is False
        assert "sha256" in dup["detail"] or "dHash" in dup["detail"]

    def test_same_url_different_id_fails(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "provider": "wikimedia", "source_id": "f-1", "visual_type": "real_video", "shot_size": "wide", "provenance": _prov()},
            {"id": "v-2", "type": "video", "path": "assets/video/clip-2.mp4", "scene_id": "s2",
             "provider": "wikimedia", "source_id": "f-2", "visual_type": "real_video", "shot_size": "medium", "provenance": _prov()},
        ]
        cuts = [
            {"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 2, "source_in": 0, "source_out": 2, "reason": "a"},
            {"cut_id": "c2", "source": "v-2", "scene_id": "s2", "start": 2, "duration": 2, "source_in": 0, "source_out": 2, "reason": "b"},
        ]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        dup = _check(report, "нет дублей")
        assert dup["ok"] is False
        assert "URL" in dup["detail"]

    def test_reuse_same_span_without_reason_fails(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "provider": "wikimedia", "source_id": "f-1", "visual_type": "real_video", "shot_size": "wide", "provenance": _prov()},
            {"id": "v-1b", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s2",
             "provider": "wikimedia", "source_id": "f-1", "visual_type": "real_video", "shot_size": "medium",
             "source_in": 0, "source_out": 2, "provenance": _prov()},
        ]
        cuts = [
            {"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 2, "source_in": 0, "source_out": 2, "reason": "a"},
            {"cut_id": "c2", "source": "v-1b", "scene_id": "s2", "start": 2, "duration": 2, "source_in": 0, "source_out": 2, "reason": "b"},
        ]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        dup = _check(report, "нет дублей")
        assert dup["ok"] is False
        assert "ОТСУТСТВУЕТ" in dup["detail"] or "совпадают" in dup["detail"]


class TestLicenses:
    def test_archive_org_verify_per_item_blocks_publish(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "provider": "archive_org", "source_id": "arc-1", "visual_type": "real_video", "shot_size": "wide",
             "era": "1992", "source_tags": "department store closing",
             "provenance": _prov("https://archive.org/details/x", "Public Domain / CC (archive.org - verify per item)")},
        ]
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 3,
                 "source_in": 0, "source_out": 3, "reason": "a"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        rights = _check(report, "права на публикацию")
        assert rights["ok"] is False
        assert "неизвестные права" in rights["detail"]
        assert report["publish_ready"] is False

    def test_noncommercial_license_fails(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "provider": "archive_org", "source_id": "arc-1", "visual_type": "real_video", "shot_size": "wide",
             "era": "1992", "provenance": _prov("https://archive.org/details/x", "CC BY-NC 4.0")},
        ]
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 3,
                 "source_in": 0, "source_out": 3, "reason": "a"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "права на публикацию")["ok"] is False

    def test_missing_provenance_fails(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "provider": "wikimedia", "visual_type": "real_video", "shot_size": "wide"},
        ]
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 3,
                 "source_in": 0, "source_out": 3, "reason": "a"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "provenance v-1")["ok"] is False


class TestQuality:
    def test_low_resolution_asset_fails(self, tmp_path):
        _make_project(tmp_path)
        _video(tmp_path / "doc-test" / "assets" / "video" / "clip-1.mp4", 4.0, "320x180")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "разрешение исходника v-1")["ok"] is False

    def test_blurry_asset_fails(self, tmp_path):
        project = _make_project(tmp_path)
        blurred = project / "assets" / "video" / "clip-1.mp4"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(blurred),
             "-vf", "boxblur=20:5", "-c:a", "copy", str(blurred.with_name("blurred.mp4"))],
            capture_output=True, check=True, timeout=180,
        )
        blurred.unlink()
        blurred.with_name("blurred.mp4").rename(blurred)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "резкость v-1")["ok"] is False

    def test_final_not_1080p_fails(self, tmp_path):
        project = _make_project(tmp_path)
        _video(project / "renders" / "final.mp4", 5.0, "640x360")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "final ровно 1920x1080")["ok"] is False

    def test_missing_era_for_archive_fails(self, tmp_path):
        assets = [
            {"id": "v-1", "type": "video", "path": "assets/video/clip-1.mp4", "scene_id": "s1",
             "provider": "archive_org", "source_id": "arc-1", "visual_type": "archive_photo", "shot_size": "archival",
             "provenance": _prov("https://archive.org/details/x", "CC BY-SA 2.0")},
        ]
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 3,
                 "source_in": 0, "source_out": 3, "reason": "a"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "эпоха v-1")["ok"] is False


class TestMotion:
    def test_static_video_fails_motion(self, tmp_path):
        # Статичный клип (solid color) — движение кадров нулевое, независимо от длительности.
        project = _make_project(tmp_path)
        _video(project / "assets" / "video" / "clip-static.mp4", 4.0, static=True)
        assets = [
            {"id": "v-2", "type": "video", "path": "assets/video/clip-static.mp4", "scene_id": "s2",
             "provider": "wikimedia", "source_id": "f-2", "visual_type": "real_video", "shot_size": "medium",
             "provenance": _prov("https://commons.wikimedia.org/wiki/File:Y.webm")},
        ]
        cuts = [{"cut_id": "c1", "source": "v-2", "scene_id": "s2", "start": 0, "duration": 3,
                 "source_in": 0, "source_out": 3, "reason": "a"}]
        _make_project(tmp_path, assets=assets, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "реальное движение")["ok"] is False

    def test_missing_source_in_out_fails(self, tmp_path):
        cuts = [{"cut_id": "c1", "source": "v-1", "scene_id": "s1", "start": 0, "duration": 3, "reason": "a"}]
        _make_project(tmp_path, cuts=cuts)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "source_in/source_out")["ok"] is False


class TestShotListConsistency:
    def _write(self, project: Path, beat_phrase: str) -> None:
        shot_list = {"version": "1.0", "metadata": {"project_id": project.name}, "beats": [
            {"beat_id": "b-001", "phrase": beat_phrase, "shot": "тестовый кадр",
             "shot_size": "wide", "camera": "static",
             "queries": ["test query", "second query"], "sources": ["wikimedia"],
             "visual_type": "real_video"},
        ]}
        (project / "artifacts" / "shot_list.json").write_text(json.dumps(shot_list, ensure_ascii=False), encoding="utf-8")
        script = {"sections": [{"id": "s1", "text": "Полная фраза сценария без обрезания.", "start": 0, "end": 3}]}
        (project / "artifacts" / "script.yaml").write_text(
            "sections:\n  - id: s1\n    text: \"Полная фраза сценария без обрезания.\"\n    start: 0\n    end: 3\n",
            encoding="utf-8",
        )

    def test_truncated_phrase_fails(self, tmp_path):
        project = _make_project(tmp_path)
        self._write(project, "Полная фраза сценария")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "shot_list соответствует")["ok"] is False

    def test_exact_phrase_passes(self, tmp_path):
        project = _make_project(tmp_path)
        self._write(project, "Полная фраза сценария без обрезания.")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "shot_list соответствует")["ok"] is True


class TestPublishGates:
    """publish_ready = технический QA + права + CLIP/vision + редакционное утверждение."""

    def test_publish_ready_requires_all_gates(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["publish_ready"] is True
        assert set(report["gates"]) >= {"technical", "rights", "clip_vision", "editorial"}

    def test_mismatch_blocks_acceptance(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project, verdict="mismatch")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["publish_ready"] is False

    def test_ambiguous_blocks_acceptance(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project, verdict="ambiguous")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["publish_ready"] is False

    def test_awaiting_human_never_publish_ready(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project, editorial_status="awaiting_human")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["publish_ready"] is False
        assert report["gates"]["editorial"]["status"] == "awaiting_human"

    def test_missing_clip_report_blocks(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project)
        (project / "artifacts" / "clip_vision_report.json").unlink()
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["publish_ready"] is False

    def test_publish_ready_not_only_licenses(self, tmp_path):
        # лицензии в порядке, но нет CLIP/vision и редакционного утверждения
        _make_project(tmp_path)
        report = check_project("doc-test", projects_dir=tmp_path)
        assert report["gates"]["rights"]["passed"] is True
        assert report["publish_ready"] is False

    def test_final_must_be_exactly_1080p(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project)
        _video(project / "renders" / "final.mp4", 5.0, "1280x720")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "final ровно 1920x1080")["ok"] is False
        assert report["publish_ready"] is False

    def test_source_resolution_split_from_final(self, tmp_path):
        project = _make_project(tmp_path)
        _write_gate_artifacts(project)
        _video(project / "assets" / "video" / "clip-1.mp4", 4.0, "320x180")
        report = check_project("doc-test", projects_dir=tmp_path)
        assert _check(report, "разрешение исходника v-1")["ok"] is False
        assert _check(report, "final ровно 1920x1080")["ok"] is True
