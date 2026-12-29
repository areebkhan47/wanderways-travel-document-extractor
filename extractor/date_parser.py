import re
from datetime import datetime


def normalize_date(date_text):

    date_text = date_text.strip()

    # Supported date formats
    formats = [
        "%d/%m/%Y",
        "%d-%m-%Y",
        "%Y/%m/%d",
        "%Y-%m-%d",
        "%b %d, %Y",
        "%B %d, %Y",
        "%d %b %Y",
        "%d %B %Y",
    ]

    for date_format in formats:

        try:
            parsed_date = datetime.strptime(
                date_text,
                date_format
            )

            return parsed_date.strftime("%Y-%m-%d")

        except ValueError:
            continue

    raise ValueError(
        f"Unsupported or invalid date format: {date_text}"
    )


def extract_and_normalize_dates(document_text):

    date_fields = [
        "issue_date",
        "travel_start_date",
        "travel_end_date",
    ]

    normalized_dates = {}

    for field in date_fields:

        field_pattern = field.replace("_", r"\s+")
        pattern = rf"{field_pattern}\s*:?\s*(.+)"

        match = re.search(
            pattern,
            document_text,
            re.IGNORECASE
        )

        if not match:
            continue

        date_text = match.group(1).strip()

        date_match = re.search(
            r"\d{1,4}[/-]\d{1,2}[/-]\d{2,4}|"
            r"[A-Za-z]{3,9}\s+\d{1,2},?\s+\d{4}|"
            r"\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4}",
            date_text
        )

        if not date_match:
            continue

        try:
            normalized_dates[field] = normalize_date(
                date_match.group()
            )

        except ValueError:
            # Ignore invalid dates, such as incorrect OCR output.
            continue

    # Return only after checking all three date fields.
    return normalized_dates