import pytest

from src.clients.vat_client import VatClient
from src.utils.assertions import assert_json, assert_status


@pytest.mark.positive
@pytest.mark.smoke
def test_valid_eu_vat_returns_registered_company(
    vat_client: VatClient, google_ie_vat: str
) -> None:
    response = vat_client.validate_vat(google_ie_vat)
    assert_status(response, 200)
    body = assert_json(response)

    assert body["valid"] is True
    assert body["country_code"] == "IE"
    assert body["vat_number"] == "6388047V"
    assert "GOOGLE" in (body.get("name") or "").upper()
    assert body.get("address")


@pytest.mark.positive
def test_well_formed_but_unregistered_vat_is_not_valid(vat_client: VatClient) -> None:
    response = vat_client.validate_vat("DE123456788")
    assert_status(response, 200)
    body = assert_json(response)

    assert body["valid"] is False
    assert body["country_code"] == "DE"
    assert body["vat_number"] == "123456788"


@pytest.mark.positive
@pytest.mark.smoke
def test_default_rates_use_eur_base_and_include_usd(vat_client: VatClient) -> None:
    response = vat_client.rates()
    assert_status(response, 200)
    body = assert_json(response)

    assert body["base"] == "EUR"
    assert body["rates"]["EUR"] == 1.0
    assert body["rates"]["USD"] > 0


@pytest.mark.positive
def test_rates_can_be_rebased_to_usd(vat_client: VatClient) -> None:
    response = vat_client.rates(base="USD")
    assert_status(response, 200)
    body = assert_json(response)

    assert body["base"] == "USD"
    assert body["rates"]["USD"] == 1.0
    assert body["rates"]["EUR"] > 0


@pytest.mark.positive
def test_currency_catalog_includes_euro(vat_client: VatClient) -> None:
    response = vat_client.currencies()
    assert_status(response, 200)
    body = assert_json(response)

    assert "EUR" in body
    assert body["EUR"]["name"] == "Euro"
    assert body["EUR"]["symbol"] == "EUR"


@pytest.mark.positive
def test_geolocate_returns_country_for_caller(vat_client: VatClient) -> None:
    response = vat_client.geolocate()
    assert_status(response, 200)
    body = assert_json(response)

    assert body["country_code"]
    assert body["name"]
    assert body["ip"]
