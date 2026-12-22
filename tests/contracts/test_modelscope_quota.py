"""Контрактные тесты предохранителя GPU-квоты ModelScope.

Без сети и ключей: журнал пишется во временный файл, лимит задаётся env.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from tools.graphics._modelscope_bridge import (
    ModelScopeBridgeError,
    assert_within_gpu_quota,
    gpu_hours_limit,
    log_modelscope_usage,
    weekly_gpu_hours,
    warn_approaching_gpu_quota,
)


def _entry(ts: datetime, gpu_hours: float, status: str = "complete") -> dict:
    return {"ts": ts.isoformat(), "job": "test", "slug": "o/test", "status": status, "gpu_hours": gpu_hours}


class TestQuotaAccounting:
    def test_default_limit_36_from_env_free_quota(self, monkeypatch):
        monkeypatch.delenv("MODELSCOPE_GPU_HOURS_LIMIT", raising=False)
        assert gpu_hours_limit() == 36.0

    def test_env_override(self, monkeypatch):
        monkeypatch.setenv("MODELSCOPE_GPU_HOURS_LIMIT", "10")
        assert gpu_hours_limit() == 10.0

    def test_weekly_sum_only_last_7_days(self, tmp_path):
        log = tmp_path / "logs" / "modelscope_usage.jsonl"
        log.parent.mkdir(parents=True)
        now = datetime.now(timezone.utc)
        rows = [
            _entry(now - timedelta(days=1), 5.0),
            _entry(now - timedelta(days=6), 7.0),
            _entry(now - timedelta(days=8), 999.0),  # вне окна — не считается
        ]
        log.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        assert weekly_gpu_hours(log, now=now) == pytest.approx(12.0)

    def test_log_appends_jsonl(self, tmp_path):
        log = tmp_path / "usage.jsonl"
        log_modelscope_usage(job="j", slug="o/j", status="complete", gpu_hours=1.23456, log_path=log)
        data = json.loads(log.read_text(encoding="utf-8").strip())
        assert data["status"] == "complete"
        assert data["gpu_hours"] == pytest.approx(1.2346)
        assert data["slug"] == "o/j"

    def test_circuit_breaker_blocks_over_limit(self, tmp_path, monkeypatch):
        log = tmp_path / "usage.jsonl"
        now = datetime.now(timezone.utc)
        log.write_text(json.dumps(_entry(now, 40.0)) + "\n", encoding="utf-8")
        monkeypatch.setenv("MODELSCOPE_GPU_HOURS_LIMIT", "36")
        with pytest.raises(ModelScopeBridgeError) as exc:
            assert_within_gpu_quota(log)
        message = str(exc.value)
        assert "GPU-ч" in message or "MODELSCOPE_GPU_HOURS_LIMIT" in message

    def test_circuit_breaker_allows_under_limit(self, tmp_path, monkeypatch):
        log = tmp_path / "usage.jsonl"
        log_modelscope_usage(job="j", status="complete", gpu_hours=2.0, log_path=log)
        monkeypatch.setenv("MODELSCOPE_GPU_HOURS_LIMIT", "36")
        assert_within_gpu_quota(log)  # не бросает

    def test_warn_approaching_limit_at_80_percent(self, tmp_path, monkeypatch):
        log = tmp_path / "usage.jsonl"
        now = datetime.now(timezone.utc)
        # 30 / 36 = 83% >= 80% -> warning
        log.write_text(json.dumps(_entry(now, 30.0)) + "\n", encoding="utf-8")
        monkeypatch.setenv("MODELSCOPE_GPU_HOURS_LIMIT", "36")
        msg = warn_approaching_gpu_quota(log)
        assert msg is not None
        assert "близок к лимиту" in msg
        assert "30.00 / 36.00" in msg

    def test_no_warn_under_80_percent(self, tmp_path, monkeypatch):
        log = tmp_path / "usage.jsonl"
        now = datetime.now(timezone.utc)
        # 20 / 36 = 55% < 80% -> no warning
        log.write_text(json.dumps(_entry(now, 20.0)) + "\n", encoding="utf-8")
        monkeypatch.setenv("MODELSCOPE_GPU_HOURS_LIMIT", "36")
        assert warn_approaching_gpu_quota(log) is None
