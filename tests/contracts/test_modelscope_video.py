"""Contract tests for the ModelScope video tool.

No ModelScope credentials, no network, no real ModelScope call.  Mock path is
exercised explicitly and must be marked ``mock: true`` in metadata.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from tools.base_tool import (
    ToolRuntime,
    ToolStability,
    ToolStatus,
    ToolTier,
)
from tools.graphics import modelscope_video as module
from tools.graphics.modelscope_video import ModelScopeVideo

REPO_ROOT = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------------
# Contract
# ------------------------------------------------------------------


class TestContract:
    def test_inherits_base_tool(self):
        assert issubclass(ModelScopeVideo, module.BaseTool)

    def test_identity(self):
        tool = ModelScopeVideo()
        assert tool.name == "modelscope_video"
        assert tool.provider == "modelscope"
        assert tool.capability == "video_generation"
        assert tool.tier == ToolTier.GENERATE
        assert tool.stability == ToolStability.EXPERIMENTAL
        assert tool.runtime == ToolRuntime.API
        assert tool.dependencies == ["env:MODELSCOPE_ACCESS_TOKEN"]
        assert "prompt" in tool.input_schema["required"]

    def test_agent_skill_pointers_resolve(self):
        for skill in ModelScopeVideo().agent_skills:
            assert (REPO_ROOT / ".agents" / "skills" / skill / "SKILL.md").exists(), skill

    def test_input_schema_defaults(self):
        props = ModelScopeVideo().input_schema["properties"]
        for name in ("prompt", "negative_prompt", "width", "height", "duration_seconds",
                     "fps", "seed", "num_inference_steps", "guidance_scale", "model",
                     "operation", "reference_image_path", "output_path", "mock",
                     "cpu_fallback", "quota_log_path", "checkpoint_path",
                     "poll_timeout_seconds", "poll_interval_seconds"):
            assert name in props, name
        assert set(props["model"]["enum"]) == {"damo/text-to-video-synthesis"}
        assert set(props["operation"]["enum"]) == {"text_to_video", "image_to_video"}
        assert props["cpu_fallback"]["default"] is False
        assert props["mock"]["default"] is False


# ------------------------------------------------------------------
# Discovery and status
# ------------------------------------------------------------------


class TestDiscoveryAndStatus:
    def test_registry_discovers_tool(self, isolated_tool_registry):
        isolated_tool_registry.discover()
        tool = isolated_tool_registry.get("modelscope_video")
        assert tool is not None
        assert tool.provider == "modelscope"
        assert tool in isolated_tool_registry.get_by_capability("video_generation")

    def test_unavailable_without_credentials(self, monkeypatch):
        monkeypatch.delenv("MODELSCOPE_ACCESS_TOKEN", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_MOCK", raising=False)
        assert ModelScopeVideo().get_status() == ToolStatus.UNAVAILABLE

    def test_execute_without_credentials_fails_verbally(self, monkeypatch, tmp_path):
        monkeypatch.delenv("MODELSCOPE_ACCESS_TOKEN", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_MOCK", raising=False)
        result = ModelScopeVideo().execute({
            "prompt": "a harbor at dawn",
            "output_path": str(tmp_path / "out.mp4"),
        })
        assert result.success is False
        assert result.error is not None
        assert "ModelScope" in result.error
        assert "MODELSCOPE_ACCESS_TOKEN" in result.error


# ------------------------------------------------------------------
# Mock generation (offline)
# ------------------------------------------------------------------


class TestMock:
    def test_mock_writes_placeholder_and_marks_metadata(self, monkeypatch, tmp_path):
        monkeypatch.setenv("OPENMONTAGE_MODELSCOPE_MOCK", "1")
        out = tmp_path / "scene" / "clip.mp4"
        result = ModelScopeVideo().execute({
            "prompt": "a harbor at dawn",
            "output_path": str(out),
            "seed": 7,
            "duration_seconds": 5,
            "mock": True,
        })
        assert result.success, result.error
        assert out.exists()
        assert result.artifacts == [str(out)]
        assert result.data["mock"] is True
        assert result.data["provider"] == "modelscope-mock"
        assert result.data["mode"] == "mock"
        assert "not a substitute" in (result.data.get("note") or "").lower()
        assert result.data["format"] == "mp4"

    def test_mock_respects_duration_and_resolution(self, monkeypatch, tmp_path):
        monkeypatch.setenv("OPENMONTAGE_MODELSCOPE_MOCK", "1")
        out = tmp_path / "clip.mp4"
        result = ModelScopeVideo().execute({
            "prompt": "x", "output_path": str(out),
            "width": 640, "height": 360, "duration_seconds": 8, "mock": True,
        })
        assert result.success, result.error
        assert result.data["width"] == 640
        assert result.data["height"] == 360
        assert result.data["duration_seconds"] == 8.0


# ------------------------------------------------------------------
# CPU fallback is explicit, never silent
# ------------------------------------------------------------------


class TestCpuFallback:
    def test_cpu_fallback_defaults_false(self):
        props = ModelScopeVideo().input_schema["properties"]
        assert props["cpu_fallback"]["default"] is False

    def test_cpu_fallback_does_not_silently_substitute(self, monkeypatch, tmp_path):
        monkeypatch.delenv("MODELSCOPE_ACCESS_TOKEN", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_MOCK", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_CPU_FALLBACK", raising=False)
        out = tmp_path / "clip.mp4"
        result = ModelScopeVideo().execute({
            "prompt": "x", "output_path": str(out),
            "cpu_fallback": True,
        })
        assert result.success is False
        assert result.error is not None
        assert "modelscope SDK" in result.error
        assert "CPU" in result.error or "cpu" in result.error.lower()
        assert result.data.get("cpu_fallback") is True
        assert result.data.get("draft_only") is True
