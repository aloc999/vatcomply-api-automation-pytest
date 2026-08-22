from __future__ import annotations

import pytest

from src.clients.vat_client import VatClient
from src.config import Settings, load_settings


@pytest.fixture(scope="session")
def settings() -> Settings:
    return load_settings()


@pytest.fixture(scope="session")
def vat_client(settings: Settings) -> VatClient:
    return VatClient(settings)


@pytest.fixture(scope="session")
def google_ie_vat() -> str:
    return "IE6388047V"
