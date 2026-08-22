import pytest

from src.clients.vat_client import VatClient
from src.schemas.vat import (
    CURRENCY_ENTRY_SCHEMA,
    ERROR_SCHEMA,
    GEOLOCATE_SCHEMA,
    RATES_RESPONSE_SCHEMA,
    VAT_RESPONSE_SCHEMA,
)
from src.utils.assertions import assert_json, assert_schema, assert_status


@pytest.mark.schema
@pytest.mark.smoke
def test_valid_vat_payload_matches_contract(
    vat_client: VatClient, google_ie_vat: str
) -> None:
    response = vat_client.validate_vat(google_ie_vat)
    assert_status(response, 200)
    assert_schema(assert_json(response), VAT_RESPONSE_SCHEMA)


@pytest.mark.schema
def test_unregistered_vat_payload_matches_same_contract(vat_client: VatClient) -> None:
    response = vat_client.validate_vat("DE123456788")
    assert_status(response, 200)
    assert_schema(assert_json(response), VAT_RESPONSE_SCHEMA)


@pytest.mark.schema
def test_rates_payload_matches_contract(vat_client: VatClient) -> None:
    response = vat_client.rates(base="EUR")
    assert_status(response, 200)
    assert_schema(assert_json(response), RATES_RESPONSE_SCHEMA)


@pytest.mark.schema
def test_currency_entries_match_contract(vat_client: VatClient) -> None:
    response = vat_client.currencies()
    assert_status(response, 200)
    body = assert_json(response)
    assert isinstance(body, dict)
    for code, entry in list(body.items())[:5]:
        assert len(code) == 3
        assert_schema(entry, CURRENCY_ENTRY_SCHEMA)


@pytest.mark.schema
def test_geolocate_payload_matches_contract(vat_client: VatClient) -> None:
    response = vat_client.geolocate()
    assert_status(response, 200)
    assert_schema(assert_json(response), GEOLOCATE_SCHEMA)


@pytest.mark.schema
@pytest.mark.negative
def test_error_payload_matches_contract(vat_client: VatClient) -> None:
    response = vat_client.validate_vat("INVALID")
    assert_status(response, 400)
    assert_schema(assert_json(response), ERROR_SCHEMA)
