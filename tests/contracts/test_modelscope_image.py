"""Contract tests for the ModelScope image tool.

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
from tools.graphics import modelscope_image as module
from tools.graphics.modelscope_image import ModelScopeImage

REPO_ROOT = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------------
# Contract
# ------------------------------------------------------------------


class TestContract:
    def test_inherits_base_tool(self):
        assert issubclass(ModelScopeImage, module.BaseTool)

    def test_identity(self):
        tool = ModelScopeImage()
        assert tool.name == "modelscope_image"
        assert tool.provider == "modelscope"
        assert tool.capability == "image_generation"
        assert tool.tier == ToolTier.GENERATE
        assert tool.stability == ToolStability.EXPERIMENTAL
        assert tool.runtime == ToolRuntime.API
        assert tool.dependencies == ["env:MODELSCOPE_ACCESS_TOKEN"]
        assert "prompt" in tool.input_schema["required"]

    def test_agent_skill_pointers_resolve(self):
        for skill in ModelScopeImage().agent_skills:
            assert (REPO_ROOT / ".agents" / "skills" / skill / "SKILL.md").exists(), skill

    def test_input_schema_defaults(self):
        props = ModelScopeImage().input_schema["properties"]
        for name in ("prompt", "negative_prompt", "width", "height", "seed",
                     "num_inference_steps", "guidance_scale", "model", "output_path",
                     "mock", "cpu_fallback", "quota_log_path", "checkpoint_path",
                     "poll_timeout_seconds", "poll_interval_seconds"):
            assert name in props, name
        assert set(props["model"]["enum"]) == {
            "damo/text-to-image-sd",
            "damo/diffusers-v1-5",
        }
        assert props["cpu_fallback"]["default"] is False
        assert props["mock"]["default"] is False


# ------------------------------------------------------------------
# Discovery and status
# ------------------------------------------------------------------


class TestDiscoveryAndStatus:
    def test_registry_discovers_tool(self, isolated_tool_registry):
        isolated_tool_registry.discover()
        tool = isolated_tool_registry.get("modelscope_image")
        assert tool is not None
        assert tool.provider == "modelscope"
        assert tool in isolated_tool_registry.get_by_capability("image_generation")

    def test_unavailable_without_credentials(self, monkeypatch):
        monkeypatch.delenv("MODELSCOPE_ACCESS_TOKEN", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_MOCK", raising=False)
        assert ModelScopeImage().get_status() == ToolStatus.UNAVAILABLE

    def test_execute_without_credentials_fails_verbally(self, monkeypatch, tmp_path):
        monkeypatch.delenv("MODELSCOPE_ACCESS_TOKEN", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_MOCK", raising=False)
        result = ModelScopeImage().execute({
            "prompt": "a harbor at dawn",
            "output_path": str(tmp_path / "out.png"),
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
        out = tmp_path / "scene" / "image.png"
        result = ModelScopeImage().execute({
            "prompt": "a harbor at dawn",
            "output_path": str(out),
            "seed": 7,
            "mock": True,
        })
        assert result.success, result.error
        assert out.exists()
        assert result.artifacts == [str(out)]
        assert result.data["mock"] is True
        assert result.data["provider"] == "modelscope-mock"
        assert result.data["mode"] == "mock"
        assert "not a substitute" in (result.data.get("note") or "").lower()

    def test_mock_respects_dimensions_and_model(self, monkeypatch, tmp_path):
        monkeypatch.setenv("OPENMONTAGE_MODELSCOPE_MOCK", "1")
        out = tmp_path / "image.png"
        result = ModelScopeImage().execute({
            "prompt": "x", "output_path": str(out),
            "width": 512, "height": 512, "model": "damo/diffusers-v1-5", "mock": True,
        })
        assert result.success, result.error
        assert result.data["width"] == 512
        assert result.data["height"] == 512
        assert result.data["model"] == "modelscope-image (mock)"


# ------------------------------------------------------------------
# CPU fallback is explicit, never silent
# ------------------------------------------------------------------


class TestCpuFallback:
    def test_cpu_fallback_defaults_false(self):
        props = ModelScopeImage().input_schema["properties"]
        assert props["cpu_fallback"]["default"] is False

    def test_cpu_fallback_does_not_silently_substitute(self, monkeypatch, tmp_path):
        monkeypatch.delenv("MODELSCOPE_ACCESS_TOKEN", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_MOCK", raising=False)
        monkeypatch.delenv("OPENMONTAGE_MODELSCOPE_CPU_FALLBACK", raising=False)
        out = tmp_path / "image.png"
        result = ModelScopeImage().execute({
            "prompt": "x", "output_path": str(out),
            "cpu_fallback": True,
        })
        # CPU fallback is local (no ModelScope token needed). When the SDK is
        # missing it fails verbally and is explicitly marked draft-only; it never
        # silently produces a final-quality image.
        assert result.success is False
        assert result.error is not None
        assert "modelscope SDK" in result.error
        assert "CPU" in result.error or "cpu" in result.error.lower()
        assert result.data.get("cpu_fallback") is True
        assert result.data.get("draft_only") is True

    def test_cpu_fallback_is_draft_only_flag(self):
        """cpu_fallback is an explicit opt-in flag, never a silent quality substitute."""
        tool = ModelScopeImage()
        assert "cpu_fallback" in tool.input_schema["properties"]
        assert tool.input_schema["properties"]["cpu_fallback"]["default"] is False
        assert "draft" in (tool.input_schema["properties"]["cpu_fallback"].get("description") or "").lower()
