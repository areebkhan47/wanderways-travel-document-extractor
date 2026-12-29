from pydantic import ValidationError

from extractor.schema import TravelDocument


def validate_extracted_data(data):

    try:
        document = TravelDocument.model_validate(data)

        return {
            "success": True,
            "data": document.model_dump(mode="json"),
            "errors": [],
        }

    except ValidationError as error:

        field_errors = []

        for item in error.errors():

            field_name = ".".join(
                str(part) for part in item["loc"]
            )

            field_errors.append({
                "field": field_name,
                "message": item["msg"],
                "error_type": item["type"],
            })

        return {
            "success": False,
            "data": None,
            "errors": field_errors,
        }