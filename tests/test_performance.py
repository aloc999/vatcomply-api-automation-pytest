import pytest

from src.clients.vat_client import VatClient
from src.config import Settings
from src.utils.assertions import assert_performance, assert_status, elapsed_ms


@pytest.mark.performance
@pytest.mark.smoke
@pytest.mark.parametrize(
    "label,call",
    [
        ("vat", lambda client: client.validate_vat("IE6388047V")),
        ("rates", lambda client: client.rates()),
        ("currencies", lambda client: client.currencies()),
    ],
    ids=["vat", "rates", "currencies"],
)
def test_core_endpoints_respond_within_budget(
    vat_client: VatClient,
    settings: Settings,
    label: str,
    call,
) -> None:
    response = call(vat_client)
    assert_status(response, 200)
    took = assert_performance(response, settings.max_response_ms)
    print(f"{label} responded in {took:.1f}ms (budget {settings.max_response_ms:.0f}ms)")


@pytest.mark.performance
def test_error_responses_are_also_fast(
    vat_client: VatClient, settings: Settings
) -> None:
    response = vat_client.validate_vat("INVALID")
    assert response.status_code >= 400
    took = elapsed_ms(response)
    print(f"invalid vat responded in {took:.1f}ms")
    assert took < settings.max_response_ms
