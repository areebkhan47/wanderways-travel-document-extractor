import json
import time
from pathlib import Path
from decimal import Decimal

from extractor.main import process_document

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LABELS_FILE = PROJECT_ROOT / "labels" / "ground_truth.json"
REPORT_FILE = PROJECT_ROOT / "docs" / "accuracy_report.json"

FIELDS = [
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


def normalize_value(value):
    if value is None:
        return None

    if isinstance(value, (int, float, Decimal)):
        return Decimal(str(value))

    return str(value).strip()


def evaluate_documents():

    with open(LABELS_FILE, "r", encoding="utf-8") as file:
        labels = json.load(file)

    valid_documents = [
        item for item in labels
        if item["file_status"] == "valid"
    ]

    field_correct = {field: 0 for field in FIELDS}

    total_documents = len(valid_documents)
    successful_extractions = 0
    completely_correct = 0
    total_processing_time = 0

    total_fields = total_documents * len(FIELDS)

    print(f"\nEvaluating {total_documents} documents...\n")

    for index, label in enumerate(valid_documents, start=1):

        file_path = PROJECT_ROOT / label["file_path"]

        print(f"\n[{index}/{total_documents}] {label['file_path']}")

        start_time = time.perf_counter()

        result = process_document(file_path)

        processing_time = time.perf_counter() - start_time
        total_processing_time += processing_time

        print(f"Processing time: {processing_time:.2f} seconds")

        if not result["success"]:
            print("Extraction failed.")
            for error in result["errors"]:
                print(error["message"])
            continue

        successful_extractions += 1

        extracted = result["data"]
        document_correct = True

        for field in FIELDS:

            expected = normalize_value(label[field])
            actual = normalize_value(extracted.get(field))

            if expected == actual:
                field_correct[field] += 1
            else:
                document_correct = False
                print(
                    f"Mismatch - {field}: "
                    f"Expected={expected}, Actual={actual}"
                )

        if document_correct:
            completely_correct += 1

    overall_correct = sum(field_correct.values())

    overall_accuracy = (
        overall_correct / total_fields * 100
        if total_fields else 0
    )

    document_accuracy = (
        completely_correct / total_documents * 100
        if total_documents else 0
    )

    average_processing_time = (
        total_processing_time / total_documents
        if total_documents else 0
    )

    field_accuracy = {
        field: {
            "correct": field_correct[field],
            "total": total_documents,
            "accuracy_percent": round(
                field_correct[field] / total_documents * 100, 2
            ) if total_documents else 0
        }
        for field in FIELDS
    }

    report = {
        "total_valid_documents": total_documents,
        "successful_extractions": successful_extractions,
        "completely_correct_documents": completely_correct,
        "field_accuracy": field_accuracy,
        "overall_field_accuracy_percent": round(overall_accuracy, 2),
        "document_accuracy_percent": round(document_accuracy, 2),
        "total_processing_time_seconds": round(
            total_processing_time, 2
        ),
        "average_processing_time_seconds": round(
            average_processing_time, 2
        ),
        "inference_provider": "Local Ollama",
        "api_cost": 0,
        "api_cost_note": (
            "No paid inference API is used. Electricity and local "
            "hardware costs are not included."
        )
    }

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n" + "=" * 55)
    print("FINAL EXTRACTION ACCURACY REPORT")
    print("=" * 55)

    for field, result in field_accuracy.items():
        print(
            f"{field}: {result['correct']}/{result['total']} "
            f"({result['accuracy_percent']}%)"
        )

    print(f"\nOverall field accuracy: {overall_accuracy:.2f}%")
    print(f"Successful extractions: {successful_extractions}/{total_documents}")
    print(f"Completely correct documents: {completely_correct}/{total_documents}")
    print(f"Total processing time: {total_processing_time:.2f} seconds")
    print(f"Average processing time: {average_processing_time:.2f} seconds")
    print("API cost: $0.00 (local Ollama)")
    print(f"\nReport saved to: {REPORT_FILE}")


if __name__ == "__main__":
    evaluate_documents()