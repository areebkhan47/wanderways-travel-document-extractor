import random
import uuid
from datetime import date, timedelta
from faker import Faker
import json
from pathlib import Path

fake = Faker()

# Fixed seed makes generated data reproducible.
Faker.seed(42)
random.seed(42)


CURRENCIES = ["USD", "EUR", "GBP", "PKR", "AED"]

SUPPLIERS = [
    "Skyline Travels",
    "Global Air Services",
    "Wander Tours Ltd",
    "Horizon Holidays",
    "Elite Travel Solutions",
]


def generate_travel_record(document_type, index):
    """
    Generate one fictional travel invoice or booking form.

    The returned dictionary will be used for both:
    1. Generating the document.
    2. Creating its ground-truth label.
    """

    if document_type not in ["invoice", "booking_form"]:
        raise ValueError("Invalid document type")

    # Generate travel dates.
    issue_date = fake.date_between(
        start_date="-1y",
        end_date="today"
    )

    travel_start_date = issue_date + timedelta(
        days=random.randint(7, 90)
    )

    travel_end_date = travel_start_date + timedelta(
        days=random.randint(2, 14)
    )

    record = {
        "document_id": f"WW-{index:03d}",
        "document_type": document_type,

        "invoice_number": (
            f"INV-{random.randint(10000, 99999)}"
            if document_type == "invoice"
            else None
        ),

        "supplier_name": random.choice(SUPPLIERS),

        "booking_reference": (
            f"WWB-{random.randint(100000, 999999)}"
        ),

        "issue_date": issue_date.isoformat(),

        "travel_start_date": travel_start_date.isoformat(),

        "travel_end_date": travel_end_date.isoformat(),

        "passenger_count": random.randint(1, 6),

        "total_amount": round(
            random.uniform(150, 5000), 2
        ),

        "currency": random.choice(CURRENCIES),
    }

    return record

def generate_records():
    """
    Generate 35 valid travel records:
    17 invoices and 18 booking forms.

    These records will later be used to generate
    documents and ground-truth labels.
    """

    records = []

    # Generate 17 invoices.
    for index in range(1, 18):
        record = generate_travel_record("invoice", index)
        records.append(record)

    # Generate 18 booking forms.
    for index in range(18, 36):
        record = generate_travel_record("booking_form", index)
        records.append(record)

    # Shuffle records to mix document types.
    random.shuffle(records)

    return records

def generate_ground_truth(records):
    """
    Create ground-truth labels from the generated records.

    Only the nine extraction fields are included,
    along with document identification metadata.
    """

    extraction_fields = [
        "invoice_number",
        "supplier_name",
        "booking_reference",
        "issue_date",
        "travel_start_date",
        "travel_end_date",
        "passenger_count",
        "total_amount",
        "currency",
    ]

    labels = []

    for record in records:
        label = {
            "document_id": record["document_id"],
            "document_type": record["document_type"],
        }

        for field in extraction_fields:
            label[field] = record[field]

        labels.append(label)

    return labels


def save_ground_truth(records):
    """
    Save ground-truth labels as a JSON file.
    """

    labels = generate_ground_truth(records)

    output_dir = Path("labels")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "ground_truth.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(labels, file, indent=4, ensure_ascii=False)

    print(f"Ground-truth labels saved: {output_file}")
    print(f"Total labels generated: {len(labels)}")