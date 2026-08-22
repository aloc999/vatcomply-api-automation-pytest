import pytest

from src.clients.vat_client import VatClient
from src.utils.assertions import assert_json, assert_status


@pytest.mark.negative
@pytest.mark.smoke
def test_vat_lookup_without_number_is_rejected(vat_client: VatClient) -> None:
    response = vat_client.validate_vat()
    assert_status(response, 422)
    body = assert_json(response)
    assert "vat_number" in body["detail"]


@pytest.mark.negative
def test_empty_vat_number_is_rejected(vat_client: VatClient) -> None:
    response = vat_client.validate_vat("")
    assert_status(response, 400)
    body = assert_json(response)
    assert "format" in body["detail"].lower()


@pytest.mark.negative
def test_malformed_vat_number_is_rejected(vat_client: VatClient) -> None:
    response = vat_client.validate_vat("INVALID")
    assert_status(response, 400)
    body = assert_json(response)
    assert "format" in body["detail"].lower()


@pytest.mark.negative
def test_unsupported_base_currency_is_rejected(vat_client: VatClient) -> None:
    response = vat_client.rates(base="ZZZ")
    assert_status(response, 400)
    body = assert_json(response)
    assert "ZZZ" in body["detail"]


@pytest.mark.negative
def test_unknown_route_returns_not_found(vat_client: VatClient) -> None:
    response = vat_client._get("/does-not-exist")
    assert_status(response, 404)
    body = assert_json(response)
    assert body["detail"]
