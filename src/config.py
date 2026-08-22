"""Configuration manager. Secrets come from the environment, never from source."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def _float(name: str, default: float) -> float:
    raw = os.getenv(name)
    return default if raw in (None, "") else float(raw)


def _optional(name: str) -> str | None:
    raw = os.getenv(name, "").strip()
    return raw or None


@dataclass(frozen=True)
class Settings:
    base_url: str
    timeout_seconds: float
    max_response_ms: float
    api_key: str | None
    api_key_header: str
    auth_probe_url: str
    auth_probe_invalid_key: str
    auth_probe_invalid_token: str

    def redacted(self) -> dict[str, str | float | None]:
        """Safe view for logs and reports — never emit the raw key."""
        return {
            "base_url": self.base_url,
            "timeout_seconds": self.timeout_seconds,
            "max_response_ms": self.max_response_ms,
            "api_key": "***" if self.api_key else None,
            "api_key_header": self.api_key_header,
            "auth_probe_url": self.auth_probe_url,
        }


def load_settings() -> Settings:
    return Settings(
        base_url=os.getenv("VAT_BASE_URL", "https://api.vatcomply.com").rstrip("/"),
        timeout_seconds=_float("VAT_TIMEOUT_SECONDS", 10),
        max_response_ms=_float("VAT_MAX_RESPONSE_MS", 1000),
        api_key=_optional("VAT_API_KEY"),
        api_key_header=os.getenv("VAT_API_KEY_HEADER", "X-Api-Key"),
        auth_probe_url=os.getenv(
            "AUTH_PROBE_URL", "https://api.trello.com/1/members/me"
        ),
        auth_probe_invalid_key=os.getenv("AUTH_PROBE_INVALID_KEY", "invalid-demo-key"),
        auth_probe_invalid_token=os.getenv(
            "AUTH_PROBE_INVALID_TOKEN", "invalid-demo-token"
        ),
    )
