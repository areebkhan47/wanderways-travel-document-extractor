import pytest

from extractor.ai_extractor import (
    extract_with_ai,
    MAX_TEXT_LENGTH
)


def test_reject_non_string_input():
    with pytest.raises(ValueError, match="must be a string"):
        extract_with_ai(123)


def test_reject_empty_input():
    with pytest.raises(ValueError, match="cannot be empty"):
        extract_with_ai("   ")


def test_reject_oversized_input():
    text = "A" * (MAX_TEXT_LENGTH + 1)

    with pytest.raises(ValueError, match="20,000 characters"):
        extract_with_ai(text)


def test_reject_non_dictionary_ai_response(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return ["invalid response"]

    monkeypatch.setattr(
        "extractor.ai_extractor.requests.post",
        lambda *args, **kwargs: FakeResponse()
    )

    with pytest.raises(RuntimeError, match="expected a JSON object"):
        extract_with_ai("Sample travel document")


def test_reject_non_dictionary_extracted_data(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return {"response": '["not", "an", "object"]'}

    monkeypatch.setattr(
        "extractor.ai_extractor.requests.post",
        lambda *args, **kwargs: FakeResponse()
    )

    with pytest.raises(RuntimeError, match="must be a JSON object"):
        extract_with_ai("Sample travel document")