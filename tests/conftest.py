# Modified by usha kandel, 2026
"""Hermetic settings: a developer's .env / VEYLORA_CHAT_* must not leak into tests."""

from __future__ import annotations

import pytest

import veylora.config


@pytest.fixture(autouse=True)
def _isolate_chat_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in (
        "VEYLORA_CHAT_BASE_URL",
        "VEYLORA_CHAT_MODEL",
        "VEYLORA_CHAT_API_KEY",
        "VEYLORA_CHAT_REASONING_EFFORT",
    ):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setattr(veylora.config, "_load_dotenv", lambda path: {})
