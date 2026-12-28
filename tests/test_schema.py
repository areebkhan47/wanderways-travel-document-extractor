import pytest

from pydantic import ValidationError
from extractor.schema import TravelDocument


def valid_invoice():
    return {
        "invoice_number": "INV-80010",
        "supplier_name": "Global Air Services",
        "booking_reference": "WWB-271339",
        "issue_date": "2026-09-14",
        "travel_start_date": "2026-12-11",
        "travel_end_date": "2026-12-15",
        "passenger_count": 4,
        "total_amount": 1990.36,
        "currency": "AED",
    }


def test_valid_invoice():
    document = TravelDocument(**valid_invoice())

    assert document.supplier_name == "Global Air Services"
    assert document.currency == "AED"


def test_booking_form_allows_null_invoice_number():
    data = valid_invoice()
    data["invoice_number"] = None

    document = TravelDocument(**data)

    assert document.invoice_number is None


def test_missing_required_field():
    data = valid_invoice()
    data.pop("supplier_name")

    with pytest.raises(ValidationError):
        TravelDocument(**data)


def test_invalid_currency():
    data = valid_invoice()
    data["currency"] = "XYZ"

    with pytest.raises(ValidationError):
        TravelDocument(**data)


def test_invalid_passenger_count():
    data = valid_invoice()
    data["passenger_count"] = "four"

    with pytest.raises(ValidationError):
        TravelDocument(**data)


def test_invalid_travel_dates():
    data = valid_invoice()
    data["travel_start_date"] = "2026-12-20"
    data["travel_end_date"] = "2026-12-15"

    with pytest.raises(ValidationError):
        TravelDocument(**data)


def test_extra_fields_are_rejected():
    data = valid_invoice()
    data["unexpected_field"] = "not allowed"

    with pytest.raises(ValidationError):
        TravelDocument(**data)