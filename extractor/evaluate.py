import json
from pathlib import Path
from decimal import Decimal

from extractor.main import process_document


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Ground truth labels file
LABELS_FILE = PROJECT_ROOT / "labels" / "ground_truth.json"

# Nine fields we want to evaluate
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

    # Load ground truth
    with open(LABELS_FILE, "r", encoding="utf-8") as file:
        labels = json.load(file)

    # Only evaluate valid documents
    valid_documents = [
        item for item in labels
        if item["file_status"] == "valid"
    ]

    field_correct = {
        field: 0 for field in FIELDS
    }

    total_documents = len(valid_documents)
    successful_documents = 0
    completely_correct = 0
    total_fields = total_documents * len(FIELDS)

    print(f"\nEvaluating {total_documents} documents...\n")

    for index, label in enumerate(valid_documents, start=1):

        file_path = PROJECT_ROOT / label["file_path"]

        print(
            f"\n[{index}/{total_documents}] "
            f"Processing {label['file_path']}"
        )

        result = process_document(file_path)

        if not result["success"]:

            print("Extraction failed.")

            for error in result["errors"]:
                print(error["message"])

            continue

        successful_documents += 1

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

    # Calculate field accuracy
    print("\n" + "=" * 50)
    print("EXTRACTION ACCURACY REPORT")
    print("=" * 50)

    for field in FIELDS:

        accuracy = (
            field_correct[field] / total_documents
        ) * 100

        print(
            f"{field}: "
            f"{field_correct[field]}/{total_documents} "
            f"({accuracy:.2f}%)"
        )

    overall_correct = sum(field_correct.values())

    overall_accuracy = (
        overall_correct / total_fields
    ) * 100 if total_fields else 0

    document_accuracy = (
        completely_correct / total_documents
    ) * 100 if total_documents else 0

    print("\n" + "-" * 50)

    print(
        f"Overall field accuracy: "
        f"{overall_correct}/{total_fields} "
        f"({overall_accuracy:.2f}%)"
    )

    print(
        f"Successful extractions: "
        f"{successful_documents}/{total_documents}"
    )

    print(
        f"Completely correct documents: "
        f"{completely_correct}/{total_documents} "
        f"({document_accuracy:.2f}%)"
    )


if __name__ == "__main__":
    evaluate_documents()