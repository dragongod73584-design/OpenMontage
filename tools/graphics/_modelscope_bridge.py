"""ModelScope Notebooks/DSW transport: auth, mock assets, GPU-quota accounting,
resume checkpoints, and CPU fallback.

Architecture note (verified against ModelScope OpenAPI at
https://modelscope.cn/.well-known/openapi.json and the Notebook docs):

ModelScope Notebooks is an **interactive Jupyter/WebIDE** environment created
manually via the web UI (Personal Center > My Notebook). The OpenAPI exposes
Users, Models, Datasets, Studios, MCP, Files, etc. but has **no Notebook/DSW
job-management tag**, and there is no ``ms`` CLI for batch job submission.
Consequently there is no programmatic "push kernel -> poll status -> download"
batch API comparable to Kaggle kernels.

This bridge therefore:

1. Authenticates via ``MODELSCOPE_ACCESS_TOKEN`` (env only, never hardcoded).
2. Provides an offline mock path (placeholder asset, ``mock: true``) that never
   silently substitutes stock material.
3. Provides an explicit CPU fallback (``cpu_fallback=True``) using the local
   ``modelscope`` SDK, prominently marked ``DRAFT / TEST ONLY`` — never a silent
   replacement for final GPU quality.
4. For the real cloud-GPU path, renders a deterministic ModelScope inference
   script and fails loudly with actionable instructions to run it manually in an
   A10 GPU Notebook instance, since no programmatic batch API exists.
5. Logs GPU hours to ``logs/modelscope_usage.jsonl`` and warns/blocks as the
   36h free GPU quota is approached/exceeded.
6. Supports resume checkpoints so a repeated call does not lose completed work.

Functions here are shared by ``modelscope_image`` and ``modelscope_video``.
"""

from __future__ import annotations

import json
import os
import subprocess
import time
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from tools.base_tool import ToolResult, ToolStatus

MODELSCOPE_ACCESS_TOKEN_ENV = "MODELSCOPE_ACCESS_TOKEN"
MODELSCOPE_API_BASE_ENV = "MODELSCOPE_API_BASE_URL"
MODELSCOPE_MOCK_ENV = "OPENMONTAGE_MODELSCOPE_MOCK"
MODELSCOPE_CPU_FALLBACK_ENV = "OPENMONTAGE_MODELSCOPE_CPU_FALLBACK"
MODELSCOPE_WORK_DIR_ENV = "OPENMONTAGE_MODELSCOPE_WORK_DIR"
MODELSCOPE_USAGE_LOG_ENV = "OPENMONTAGE_MODELSCOPE_USAGE_LOG"
MODELSCOPE_GPU_HOURS_LIMIT_ENV = "MODELSCOPE_GPU_HOURS_LIMIT"

# ModelScope free GPU (A10 24 ГБ) allowance is 36 GPU-часов total; CPU is
# unlimited. The limit is configurable via env so the owner can tune it to their
# actual remaining balance without touching code.
DEFAULT_GPU_HOURS_LIMIT = 36.0
# Warn once cumulative usage crosses this fraction of the limit.
WARN_FRACTION = 0.80

DEFAULT_POLL_INTERVAL_SECONDS = 30
DEFAULT_POLL_TIMEOUT_SECONDS = 1800

_REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_USAGE_LOG = _REPO_ROOT / "logs" / "modelscope_usage.jsonl"
DEFAULT_CHECKPOINT_DIR = _REPO_ROOT / ".modelscope-checkpoints"


class ModelScopeBridgeError(RuntimeError):
    """Raised when the ModelScope transport cannot proceed; surfaced verbatim."""


# ---------------------------------------------------------------------------
# Auth / configuration
# ---------------------------------------------------------------------------


def modelscope_configured() -> bool:
    """True when a ModelScope access token is present in the environment."""
    return bool(os.environ.get(MODELSCOPE_ACCESS_TOKEN_ENV))


def mock_enabled(inputs: dict[str, Any]) -> bool:
    """Mock mode: explicit flag or ``OPENMONTAGE_MODELSCOPE_MOCK=1`` env var."""
    return bool(inputs.get("mock")) or os.environ.get(MODELSCOPE_MOCK_ENV) == "1"


def cpu_fallback_enabled(inputs: dict[str, Any]) -> bool:
    """CPU/draft mode: explicit flag or ``OPENMONTAGE_MODELSCOPE_CPU_FALLBACK=1``."""
    return bool(inputs.get("cpu_fallback")) or os.environ.get(MODELSCOPE_CPU_FALLBACK_ENV) == "1"


def require_credentials() -> None:
    """Fail loudly when ModelScope is requested without credentials and without mock."""
    if modelscope_configured():
        return
    raise ModelScopeBridgeError(
        "ModelScope is not configured. Set MODELSCOPE_ACCESS_TOKEN "
        "(ModelScope access token from https://modelscope.cn/home -> Access Token). "
        "For offline tests pass mock=True or set OPENMONTAGE_MODELSCOPE_MOCK=1."
    )


def status_for_inputs(inputs: dict[str, Any]) -> ToolStatus:
    """Tool status: AVAILABLE when configured or mock; mock does not count as real GPU."""
    if mock_enabled(inputs):
        return ToolStatus.AVAILABLE
    if not modelscope_configured():
        return ToolStatus.UNAVAILABLE
    return ToolStatus.AVAILABLE


# ---------------------------------------------------------------------------
# GPU-quota accounting (mirrors the Kaggle P0.7 pattern, scoped to ModelScope)
# ---------------------------------------------------------------------------


def usage_log_path(log_path: Path | None = None) -> Path:
    if log_path is not None:
        return Path(log_path)
    env = os.environ.get(MODELSCOPE_USAGE_LOG_ENV)
    return Path(env) if env else DEFAULT_USAGE_LOG


def gpu_hours_limit(limit: float | None = None) -> float:
    """Лимит GPU-часов ModelScope: env -> 36.0 ( бесплатный квота A10 )."""
    if limit is not None:
        return float(limit)
    raw = os.environ.get(MODELSCOPE_GPU_HOURS_LIMIT_ENV)
    if raw:
        try:
            return float(raw)
        except ValueError:
            pass
    return DEFAULT_GPU_HOURS_LIMIT


def _parse_timestamp(value: Any):
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def weekly_gpu_hours(log_path: Path | None = None, *, now=None) -> float:
    """Сумма gpu_hours из usage-лога за последние 7 дней."""
    path = usage_log_path(log_path)
    if not path.is_file():
        return 0.0
    current = now or datetime.now(timezone.utc)
    cutoff = current - timedelta(days=7)
    total = 0.0
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        ts = _parse_timestamp(entry.get("ts"))
        if ts is None or ts < cutoff or ts > current:
            continue
        try:
            total += float(entry.get("gpu_hours") or 0.0)
        except (TypeError, ValueError):
            continue
    return total


def assert_within_gpu_quota(log_path: Path | None = None, *, limit: float | None = None) -> None:
    """Блокирует запуск при превышении лимита GPU-часов ModelScope."""
    effective_limit = gpu_hours_limit(limit)
    used = weekly_gpu_hours(log_path)
    if used >= effective_limit:
        raise ModelScopeBridgeError(
            f"Лимит GPU-часов ModelScope исчерпан: использовано {used:.2f} GPU-ч "
            f"при лимите {effective_limit:.2f} (MODELSCOPE_GPU_HOURS_LIMIT; "
            f"бесплатный квота A10 — 36 GPU-ч). Задание не отправлено. "
            f"Журнал: {usage_log_path(log_path)}."
        )


def warn_approaching_gpu_quota(log_path: Path | None = None, *, limit: float | None = None) -> str | None:
    """Возвращает предупреждающее сообщение, если расход близок к лимиту."""
    effective_limit = gpu_hours_limit(limit)
    used = weekly_gpu_hours(log_path)
    if effective_limit <= 0:
        return None
    if used >= effective_limit * WARN_FRACTION:
        return (
            f"Внимание: расход GPU-часов ModelScope близок к лимиту — "
            f"{used:.2f} / {effective_limit:.2f} GPU-ч "
            f"({used / effective_limit * 100:.0f}%). "
            f"Осталось примерно {effective_limit - used:.2f} GPU-ч. "
            f"Журнал: {usage_log_path(log_path)}."
        )
    return None


def log_modelscope_usage(
    *,
    job: str,
    slug: str = "",
    status: str,
    gpu_hours: float,
    log_path: Path | None = None,
) -> Path:
    """Дописывает запись о задании в usage-журнал (JSONL)."""
    path = usage_log_path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "job": job,
        "slug": slug,
        "status": status,
        "gpu_hours": round(float(gpu_hours), 4),
    }
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return path


# ---------------------------------------------------------------------------
# Resume checkpoints
# ---------------------------------------------------------------------------


def checkpoint_dir() -> Path:
    env = os.environ.get("OPENMONTAGE_MODELSCOPE_CHECKPOINT_DIR")
    return Path(env) if env else DEFAULT_CHECKPOINT_DIR


def _checkpoint_path(tool_name: str, idempotency_key: str) -> Path:
    return checkpoint_dir() / f"{tool_name}_{idempotency_key}.json"


def read_checkpoint(tool_name: str, idempotency_key: str) -> dict[str, Any] | None:
    path = _checkpoint_path(tool_name, idempotency_key)
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def write_checkpoint(
    tool_name: str,
    idempotency_key: str,
    *,
    status: str,
    inputs: dict[str, Any],
    output_path: str | None = None,
    script_path: str | None = None,
    gpu_hours_logged: float = 0.0,
) -> Path:
    checkpoint_dir().mkdir(parents=True, exist_ok=True)
    path = _checkpoint_path(tool_name, idempotency_key)
    entry = {
        "tool": tool_name,
        "idempotency_key": idempotency_key,
        "status": status,
        "inputs": inputs,
        "output_path": output_path,
        "script_path": script_path,
        "gpu_hours_logged": round(float(gpu_hours_logged), 4),
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    path.write_text(json.dumps(entry, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Mock assets (never a silent stock substitution)
# ---------------------------------------------------------------------------


def make_mock_image(output_path: Path, *, seed: int | None = None) -> dict[str, Any]:
    """Write a deterministic placeholder PNG and return its metadata (mock: true)."""
    try:
        from PIL import Image

        img = Image.new("RGB", (512, 512), color=(200, 200, 200))
        img.save(output_path, format="PNG")
    except Exception:
        output_path.write_bytes(
            b"\x89PNG\r\n\x1a\n"
            b"\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x02\x00\x00\x00"
            b"\x90wS\xde"
            b"\x00\x00\x00\nIDATx\x9cc\xf8\x00\x00\x00\x01\x01\x00\x05\xdd\x03\xd4\xa6"
            b"\x00\x00\x00\x00IEND\xaeB`\x82"
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    return {
        "mock": True,
        "provider": "modelscope-mock",
        "model": "modelscope-image (mock)",
        "width": 512,
        "height": 512,
        "format": "png",
        "seed": seed,
        "output": str(output_path),
        "note": "Mock placeholder — no ModelScope GPU used. not a substitute for real generation.",
    }


def make_mock_video(output_path: Path, *, duration_seconds: int = 5, seed: int | None = None) -> dict[str, Any]:
    """Write a deterministic placeholder MP4 via ffmpeg and return metadata (mock: true)."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        proc = subprocess.run(
            [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"testsrc2=duration={duration_seconds}:size=640x360:rate=24",
                "-f", "lavfi",
                "-i", f"sine=frequency=440:duration={duration_seconds}",
                "-c:v", "libx264",
                "-c:a", "aac",
                "-shortest",
                str(output_path),
            ],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        if proc.returncode != 0:
            raise ModelScopeBridgeError(f"ffmpeg mock video failed: {(proc.stderr or '').strip()}")
    except FileNotFoundError as exc:
        raise ModelScopeBridgeError("ffmpeg not available; cannot build mock video asset") from exc
    return {
        "mock": True,
        "provider": "modelscope-mock",
        "model": "modelscope-video (mock)",
        "width": 640,
        "height": 360,
        "fps": 24,
        "duration_seconds": float(duration_seconds),
        "format": "mp4",
        "seed": seed,
        "output": str(output_path),
        "note": "Mock placeholder — no ModelScope GPU used. not a substitute for real generation.",
    }


# ---------------------------------------------------------------------------
# Deterministic inference script for a manual ModelScope Notebook run
# ---------------------------------------------------------------------------


def render_inference_script(kind: str, prompt: str, inputs: dict[str, Any]) -> str:
    """Render a ModelScope SDK inference script to run manually in a Notebook.

    The script downloads the model from the ModelScope hub via
    ``snapshot_download`` and runs inference locally inside the Notebook's
    GPU (A10) environment. It writes outputs and a manifest.json so the
    driver can pick them up after the user runs the notebook cell.
    """
    model = inputs.get("model", "damo/text-to-image-sd" if kind == "image" else "damo/text-to-video-synthesis")
    negative_prompt = inputs.get("negative_prompt", "")
    width = int(inputs.get("width", 512 if kind == "image" else 768))
    height = int(inputs.get("height", 512 if kind == "image" else 512))
    seed = inputs.get("seed")
    steps = int(inputs.get("num_inference_steps", 20 if kind == "image" else 30))
    guidance = float(inputs.get("guidance_scale", 7.5))
    seed_expr = "None" if seed is None else str(seed)

    if kind == "image":
        task = "'text_to_image_synthesis'"
        pipeline_call = (
            f"result = pipe(prompt=PROMPT, negative_prompt={negative_prompt!r}, "
            f"width={width}, height={height}, seed={seed_expr}, "
            f"num_inference_steps={steps}, guidance_scale={guidance})\n"
            f"image = result.output_img if hasattr(result, 'output_img') else result[0]\n"
            f"image.save(OUTPUTS / f\"image_{{seed if seed is not None else 'rand'}}.png\")\n"
        )
        item_fields = '"width": WIDTH, "height": HEIGHT, "seed": SEED'
    else:
        task = "'text_to_video_synthesis'"
        duration = int(inputs.get("duration_seconds", 5))
        fps = int(inputs.get("fps", 24))
        pipeline_call = (
            f"result = pipe(prompt=PROMPT, negative_prompt={negative_prompt!r}, "
            f"width={width}, height={height}, num_frames={int(duration * fps)}, "
            f"num_inference_steps={steps}, guidance_scale={guidance})\n"
            f"video_path = result.output_video if hasattr(result, 'output_video') else result[0]\n"
            f"import shutil\nshutil.copy(video_path, OUTPUTS / f\"video_{{seed if seed is not None else 'rand'}}.mp4\")\n"
        )
        item_fields = (
            f'"width": WIDTH, "height": HEIGHT, "fps": FPS, '
            f'"duration_seconds": {duration}, "seed": SEED'
        )

    return f'''"""ModelScope inference script (rendered by tools.graphics._modelscope_bridge).

Run this file inside a ModelScope Notebook GPU (A10) instance. The instance must
be created manually via Personal Center > My Notebook (bind an Alibaba Cloud
account first). This script is deterministic: re-running it with the same inputs
reproduces the same script, which supports resume.

Requires: pip install modelscope torch
Auth:   set MODELSCOPE_ACCESS_TOKEN before running (or `modelscope.login()`).
"""

import json
import os
import shutil
from pathlib import Path

try:
    from modelscope.pipelines import pipeline
    from modelscope.utils.constant import Tasks
    from modelscope.hub.snapshot_download import snapshot_download
except Exception as exc:  # pragma: no cover - runtime environment check
    raise SystemExit(f"modelscope SDK not available: {{exc}}")

PROMPT = {prompt!r}
NEGATIVE_PROMPT = {negative_prompt!r}
WIDTH = {width}
HEIGHT = {height}
SEED = {seed_expr}
NUM_INFERENCE_STEPS = {steps}
GUIDANCE_SCALE = {guidance}
MODEL = {model!r}
KIND = {kind!r}

WORK = Path("/mnt/workspace")
OUTPUTS = WORK / "outputs"
OUTPUTS.mkdir(parents=True, exist_ok=True)

manifest = {{
    "kind": KIND,
    "model": MODEL,
    "provider": "modelscope",
    "runtime": "modelscope-notebook",
    "gpu": "A10",
    "seed": SEED,
    "items": [],
    "error": None,
}}

try:
    snapshot_download(MODEL)
    pipe = pipeline(task={task}, model=MODEL)
    {pipeline_call}
    manifest["items"].append({{{item_fields}, "model": MODEL}})
except Exception as exc:  # noqa: BLE001
    manifest["error"] = f"{{type(exc).__name__}}: {{exc}}"
    raise
finally:
    (WORK / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

print("MODELSCOPE_INFERENCE_DONE")
'''


# ---------------------------------------------------------------------------
# File helpers
# ---------------------------------------------------------------------------


def write_text_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_json_file(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
