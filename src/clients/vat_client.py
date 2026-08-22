"""HTTP client for the VAT Comply API (https://www.vatcomply.com/documentation)."""

from __future__ import annotations

from typing import Any

import requests

from src.config import Settings

BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)


class VatClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "User-Agent": BROWSER_UA,
            }
        )
        if settings.api_key:
            self.session.headers[settings.api_key_header] = settings.api_key

    def _get(self, path: str, params: dict[str, Any] | None = None) -> requests.Response:
        url = f"{self.settings.base_url}{path}"
        return self.session.get(
            url,
            params=params,
            timeout=self.settings.timeout_seconds,
        )

    def validate_vat(self, vat_number: str | None = None) -> requests.Response:
        params = {} if vat_number is None else {"vat_number": vat_number}
        return self._get("/vat", params)

    def rates(self, base: str | None = None, date: str | None = None) -> requests.Response:
        params: dict[str, Any] = {}
        if base:
            params["base"] = base
        if date:
            params["date"] = date
        return self._get("/rates", params)

    def currencies(self) -> requests.Response:
        return self._get("/currencies")

    def geolocate(self, ip: str | None = None) -> requests.Response:
        params = {} if ip is None else {"ip": ip}
        return self._get("/geolocate", params)
