import json
import shutil
from pathlib import Path

from generator.data_generator import (
    generate_records,
    generate_ground_truth,
)

from generator.document_generator import (
    generate_pdf_dataset,
    generate_png_dataset,
    generate_malformed_documents,
)


def clean_generated_dataset():
    """
    Remove previously generated dataset files.

    This prevents old documents from remaining
    when the dataset is regenerated.
    """

    directories = [
        Path("dataset/pdf"),
        Path("dataset/png"),
        Path("dataset/malformed"),
    ]

    for directory in directories:
        if directory.exists():
            shutil.rmtree(directory)

    print("Previous generated documents cleaned.")

def generate_complete_dataset():
    """
    Generate all valid and malformed documents
    and create their corresponding ground-truth labels.
    """

    # 1. Clean previously generated documents.
    clean_generated_dataset()

    # 2. Generate records only once.
    records = generate_records()

    # 3. Generate PDF and PNG documents.
    generate_pdf_dataset(records)
    generate_png_dataset(records)

    # 4. Generate five malformed documents.
    generate_malformed_documents()

    # 5. Create labels for valid documents.
    labels = generate_ground_truth(records)

    # Create a mapping between document IDs and file paths.
    file_mapping = {}

    invoice_records = [
        r for r in records if r["document_type"] == "invoice"
    ]

    booking_records = [
        r for r in records if r["document_type"] == "booking_form"
    ]

    for index, record in enumerate(invoice_records[:14], start=1):
        file_mapping[record["document_id"]] = (
            f"dataset/pdf/invoices/invoice_{index:02d}.pdf"
        )

    for index, record in enumerate(booking_records[:14], start=1):
        file_mapping[record["document_id"]] = (
            f"dataset/pdf/booking_forms/booking_{index:02d}.pdf"
        )

    for index, record in enumerate(invoice_records[14:17], start=1):
        file_mapping[record["document_id"]] = (
            f"dataset/png/invoices/invoice_{index:02d}.png"
        )

    for index, record in enumerate(booking_records[14:18], start=1):
        file_mapping[record["document_id"]] = (
            f"dataset/png/booking_forms/booking_{index:02d}.png"
        )

    # Add file information to valid labels.
    for label in labels:
        label["file_path"] = file_mapping[label["document_id"]]
        label["file_status"] = "valid"

    # 6. Define the nine extraction fields.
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

    # 7. Add labels for malformed documents.
    malformed_files = [
        "broken_01.pdf",
        "broken_02.pdf",
        "broken_03.pdf",
        "broken_04.png",
        "broken_05.png",
    ]

    for index, filename in enumerate(malformed_files, start=1):

        label = {
            "document_id": f"WW-MAL-{index:03d}",
            "document_type": "unknown",
            "file_path": f"dataset/malformed/{filename}",
            "file_status": "unreadable",
        }

        for field in extraction_fields:
            label[field] = None

        labels.append(label)

    # 8. Save all 40 labels.
    output_dir = Path("labels")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "ground_truth.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(labels, file, indent=4, ensure_ascii=False)

    print("\nDataset generation completed!")
    print(f"Valid documents: {len(records)}")
    print(f"Malformed documents: {len(malformed_files)}")
    print(f"Total ground-truth labels: {len(labels)}")

if __name__ == "__main__":
    generate_complete_dataset()