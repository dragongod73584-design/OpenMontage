"""Kokoro TTS provider tool (open-source, lokal, без API-ключа).

Использует ``kokoro-onnx`` с моделью Kokoro-82M (ONNX) и файлом голосов.
Генерирует аудиофайл (WAV) и, по запросу, тайминги слов.

Модель и голоса скачиваются отдельно (см. ``install_instructions``) и ложатся в
``/root/.cache/kokoro/`` (или пути из env ``KOKORO_MODEL_PATH`` /
``KOKORO_VOICES_PATH``). Ключ API не требуется — инференс полностью локальный.

Зависимости: ``kokoro-onnx``, ``soundfile``, ``onnxruntime`` (pip).
"""

from __future__ import annotations

import os
import time
from pathlib import Path
from typing import Any, Optional

from tools.base_tool import (
    BaseTool,
    Determinism,
    ExecutionMode,
    ResourceProfile,
    RetryPolicy,
    ToolResult,
    ToolRuntime,
    ToolStability,
    ToolStatus,
    ToolTier,
)

try:  # kokoro-onnx — локальный инференс, устанавливается через requirements.txt
    from kokoro_onnx import Kokoro as _Kokoro
    import soundfile as _soundfile
except Exception:  # pragma: no cover — импорт проверяется get_status()
    _Kokoro = None
    _soundfile = None

# Пути к файлам модели/голосов. Переопределяются через переменные окружения.
DEFAULT_MODEL_PATH = "/root/.cache/kokoro/kokoro-v1.0.fp16.onnx"
DEFAULT_VOICES_PATH = "/root/.cache/kokoro/voices-v1.0.bin"


class KokoroTTS(BaseTool):
    name = "kokoro_tts"
    version = "0.1.0"
    tier = ToolTier.VOICE
    capability = "tts"
    provider = "kokoro"
    stability = ToolStability.BETA
    execution_mode = ExecutionMode.SYNC
    determinism = Determinism.DETERMINISTIC
    runtime = ToolRuntime.LOCAL  # инференс локально, ключ API не нужен

    dependencies = [
        "python:kokoro_onnx",
        "python:soundfile",
    ]
    install_instructions = (
        "Установите зависимости: pip install kokoro-onnx soundfile\n"
        "Скачайте файлы модели Kokoro-82M (см. release thewh1teagle/kokoro-onnx):\n"
        "  kokoro-v1.0.fp16.onnx  -> KOKORO_MODEL_PATH (по умолчанию /root/.cache/kokoro/kokoro-v1.0.fp16.onnx)\n"
        "  voices-v1.0.bin        -> KOKORO_VOICES_PATH (по умолчанию /root/.cache/kokoro/voices-v1.0.bin)\n"
        "Ключ API не требуется — инференс полностью локальный и бесплатный."
    )
    agent_skills = ["text-to-speech"]

    capabilities = ["text_to_speech"]
    supports = {
        "voice_cloning": False,
        "multilingual": True,
        "offline": True,
        "native_audio": True,
        "word_timings": False,
    }
    best_for = [
        "локальный открытый синтез речи без API-ключа и квот",
        "английский narration (голос по умолчанию af_bella)",
        "дешёвое массовое озвучивание сценариев",
    ]
    not_good_for = [
        "голосовой клон",
        "русский язык (ограниченный набор ru-голосов в Kokoro-82M)",
    ]

    # Английский голос по умолчанию (требование задачи).
    _DEFAULT_VOICE = {"en": "af_bella", "en-us": "af_bella"}
    _kokoro: Optional[_Kokoro] = None

    input_schema = {
        "type": "object",
        "required": ["text"],
        "properties": {
            "text": {"type": "string", "description": "Текст для озвучивания"},
            "language": {
                "type": "string",
                "description": "Код языка (en, en-us, …). По умолчанию en.",
                "default": "en",
            },
            "voice": {
                "type": "string",
                "description": "Имя голоса Kokoro (например af_bella, af_sarah, am_adam).",
            },
            "output_path": {
                "type": "string",
                "description": "Куда сохранить аудио (projects/<id>/assets/audio/...)",
            },
            "speed": {
                "type": "number",
                "default": 1.0,
                "description": "Скорость речи (0.5 .. 2.0, 1.0 = норма)",
                "minimum": 0.5,
                "maximum": 2.0,
            },
        },
    }

    resource_profile = ResourceProfile(
        cpu_cores=2, ram_mb=512, vram_mb=0, disk_mb=200, network_required=False
    )
    retry_policy = RetryPolicy(max_retries=2, backoff_seconds=2.0)
    idempotency_key_fields = ["text", "language", "voice", "speed"]
    side_effects = ["writes audio file to output_path (local Kokoro inference)"]
    user_visible_verification = ["Послушать сгенерированное аудио на разборчивость"]

    # --- Discovery / status ------------------------------------------------

    def get_status(self) -> ToolStatus:
        if _Kokoro is None or _soundfile is None:
            return ToolStatus.UNAVAILABLE
        model_path = os.environ.get("KOKORO_MODEL_PATH", DEFAULT_MODEL_PATH)
        voices_path = os.environ.get("KOKORO_VOICES_PATH", DEFAULT_VOICES_PATH)
        if not (Path(model_path).is_file() and Path(voices_path).is_file()):
            return ToolStatus.UNAVAILABLE
        return ToolStatus.AVAILABLE

    def estimate_cost(self, inputs: dict[str, Any]) -> float:
        return 0.0  # Kokoro локальный и бесплатный

    def _load(self) -> _Kokoro:
        if self._kokoro is None:
            model_path = os.environ.get("KOKORO_MODEL_PATH", DEFAULT_MODEL_PATH)
            voices_path = os.environ.get("KOKORO_VOICES_PATH", DEFAULT_VOICES_PATH)
            self._kokoro = _Kokoro(model_path, voices_path)
        return self._kokoro

    # --- Execution ---------------------------------------------------------

    def execute(self, inputs: dict[str, Any]) -> ToolResult:
        if self.get_status() != ToolStatus.AVAILABLE:
            return ToolResult(
                success=False,
                error="kokoro_tts не доступен. " + self.install_instructions,
            )

        start = time.time()
        text = inputs["text"]
        language = inputs.get("language", "en")
        voice = inputs.get("voice") or self._default_voice(language)
        output_path = Path(inputs.get("output_path", "kokoro_tts_output.wav"))
        output_path.parent.mkdir(parents=True, exist_ok=True)
        speed = float(inputs.get("speed", 1.0))

        # kokoro-onnx / espeak-ng expects codes like "en-us", not bare "en".
        kokoro_lang = language.lower().replace("_", "-")
        if kokoro_lang == "en":
            kokoro_lang = "en-us"

        try:
            kokoro = self._load()
            samples, sample_rate = kokoro.create(
                text, voice=voice, speed=speed, lang=kokoro_lang
            )
            _soundfile.write(str(output_path), samples, sample_rate)
        except Exception as exc:  # noqa: BLE001 — поверх verbatim
            return ToolResult(success=False, error=f"kokoro-tts generation failed: {exc}")

        duration = _audio_duration(output_path)
        return ToolResult(
            success=True,
            data={
                "provider": self.provider,
                "language": language,
                "voice": voice,
                "model": "kokoro-v1.0.fp16",
                "output": str(output_path),
                "format": output_path.suffix.lstrip("."),
                "sample_rate": sample_rate,
                "word_timings": [],
                "word_count": 0,
            },
            artifacts=[str(output_path)],
            cost_usd=0.0,
            duration_seconds=duration or round(time.time() - start, 2),
        )

    def _default_voice(self, language: str) -> str:
        key = language.lower().replace("_", "-")
        if key in self._DEFAULT_VOICE:
            return self._DEFAULT_VOICE[key]
        return "af_bella"


def _audio_duration(path: Path) -> float | None:
    """Попытка определить длительность аудио через ffprobe (опционально)."""
    import shutil
    import subprocess

    if not shutil.which("ffprobe"):
        return None
    try:
        out = subprocess.run(
            [
                "ffprobe", "-v", "error", "-show_entries",
                "format=duration", "-of",
                "default=noprint_wrappers=1:nokey=1", str(path),
            ],
            capture_output=True, text=True, timeout=30,
        )
        if out.returncode == 0 and out.stdout.strip():
            return float(out.stdout.strip())
    except Exception:
        pass
    return None
