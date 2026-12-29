from extractor.validator import validate_extracted_data


def valid_data():
    return {
        "invoice_number": "INV-100",
        "supplier_name": "Global Air Services",
        "booking_reference": "WWB-100",
        "issue_date": "2026-09-14",
        "travel_start_date": "2026-12-11",
        "travel_end_date": "2026-12-15",
        "passenger_count": 2,
        "total_amount": 1500.50,
        "currency": "AED",
    }


def test_valid_data():
    result = validate_extracted_data(valid_data())

    assert result["success"] is True
    assert result["errors"] == []


def test_invalid_currency():
    data = valid_data()
    data["currency"] = "XYZ"

    result = validate_extracted_data(data)

    assert result["success"] is False
    assert any(
        error["field"] == "currency"
        for error in result["errors"]
    )


def test_invalid_passenger_count():
    data = valid_data()
    data["passenger_count"] = 0

    result = validate_extracted_data(data)

    assert result["success"] is False


def test_invalid_travel_dates():
    data = valid_data()
    data["travel_start_date"] = "2026-12-20"
    data["travel_end_date"] = "2026-12-15"

    result = validate_extracted_data(data)

    assert result["success"] is False


def test_missing_supplier_name():
    data = valid_data()
    del data["supplier_name"]

    result = validate_extracted_data(data)

    assert result["success"] is False
    assert any(
        error["field"] == "supplier_name"
        for error in result["errors"]
    )