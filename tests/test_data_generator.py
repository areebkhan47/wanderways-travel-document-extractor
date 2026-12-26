from datetime import date

from generator.data_generator import (
    generate_records,
    generate_ground_truth,
)


def test_total_records():
    records = generate_records()
    assert len(records) == 35


def test_document_type_counts():
    records = generate_records()

    invoices = [
        r for r in records
        if r["document_type"] == "invoice"
    ]

    booking_forms = [
        r for r in records
        if r["document_type"] == "booking_form"
    ]

    assert len(invoices) == 17
    assert len(booking_forms) == 18


def test_unique_document_ids():
    records = generate_records()

    ids = [r["document_id"] for r in records]

    assert len(ids) == len(set(ids))


def test_required_fields():
    records = generate_records()

    required_fields = {
        "invoice_number",
        "supplier_name",
        "booking_reference",
        "issue_date",
        "travel_start_date",
        "travel_end_date",
        "passenger_count",
        "total_amount",
        "currency",
    }

    for record in records:
        assert required_fields.issubset(record.keys())


def test_booking_forms_have_no_invoice_number():
    records = generate_records()

    for record in records:
        if record["document_type"] == "booking_form":
            assert record["invoice_number"] is None


def test_travel_dates_are_valid():
    records = generate_records()

    for record in records:
        issue = date.fromisoformat(record["issue_date"])
        start = date.fromisoformat(record["travel_start_date"])
        end = date.fromisoformat(record["travel_end_date"])

        assert issue < start < end


def test_ground_truth_matches_records():
    records = generate_records()
    labels = generate_ground_truth(records)

    assert len(labels) == len(records)

    for record, label in zip(records, labels):
        for field in record:
            assert record[field] == label[field]