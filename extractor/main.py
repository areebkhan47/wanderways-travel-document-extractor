import argparse
import json
import sys

from extractor.text_extractor import extract_text
from extractor.ai_extractor import extract_with_ai
from extractor.validator import validate_extracted_data
from extractor.date_parser import extract_and_normalize_dates


def process_document(file_path):

    try:
        # Step 1: Extract text from PDF
        print("Reading document...", file=sys.stderr)

        document_text = extract_text(file_path)

        # Step 2: Extract fields using AI
        print("Extracting information with AI...", file=sys.stderr)

        extracted_data = extract_with_ai(document_text)
        
        # Normalize dates using deterministic Python parsing
        normalized_dates = extract_and_normalize_dates(document_text)

        # Replace AI-generated dates with normalized dates
        extracted_data.update(normalized_dates)

        # Step 3: Validate extracted information
        print("Validating extracted information...", file=sys.stderr)

        validation_result = validate_extracted_data(extracted_data)

        return validation_result

    except Exception as error:

        return {
            "success": False,
            "data": None,
            "errors": [
                {
                    "field": "document",
                    "message": str(error),
                    "error_type": "document_processing_error"
                }
            ]
        }


def main():

    parser = argparse.ArgumentParser(
        description="WanderWays Travel Document Extractor"
    )

    parser.add_argument(
        "file_path",
        help="Path to the PDF document"
    )

    args = parser.parse_args()

    result = process_document(args.file_path)

    print(json.dumps(result, indent=4, ensure_ascii=False))

    if not result["success"]:
        sys.exit(1)


if __name__ == "__main__":
    main()