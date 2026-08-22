"""Auth and configuration contracts.

VAT Comply is public (no key). The client still loads keys from .env so the
same framework can target a protected environment. Invalid-key handling is
proven live against Trello (also an allowed Task 2 target) because that API
actually rejects bad credentials.
"""

from __future__ import annotations

import requests

from src.config import Settings
from src.utils.assertions import assert_status


def test_settings_never_expose_raw_secrets_in_redacted_view(settings: Settings) -> None:
    view = settings.redacted()
    assert view["base_url"].startswith("https://")
    if settings.api_key:
        assert view["api_key"] == "***"
        assert settings.api_key not in str(view)


def test_invalid_api_key_is_rejected_by_protected_api(settings: Settings) -> None:
    response = requests.get(
        settings.auth_probe_url,
        params={
            "key": settings.auth_probe_invalid_key,
            "token": settings.auth_probe_invalid_token,
        },
        timeout=settings.timeout_seconds,
        headers={"Accept": "application/json", "User-Agent": "24Slides-QA-Automation/1.0"},
    )
    assert_status(response, 401)
    body = response.text
    assert body, "Protected API should explain the credential failure"


def test_missing_api_key_is_rejected_by_protected_api(settings: Settings) -> None:
    response = requests.get(
        settings.auth_probe_url,
        timeout=settings.timeout_seconds,
        headers={"Accept": "application/json", "User-Agent": "24Slides-QA-Automation/1.0"},
    )
    assert response.status_code in {400, 401}
    assert response.text
