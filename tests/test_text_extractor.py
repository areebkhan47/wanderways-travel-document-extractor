import pytest
from PIL import Image

from extractor.text_extractor import extract_text, MAX_FILE_SIZE


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        extract_text("missing_document.pdf")


def test_file_size_limit(tmp_path):

    file_path = tmp_path / "large.pdf"

    file_path.write_bytes(
        b"x" * (MAX_FILE_SIZE + 1)
    )

    with pytest.raises(ValueError, match="10 MB"):
        extract_text(file_path)


def test_image_dimension_limit(tmp_path):

    file_path = tmp_path / "large.png"

    image = Image.new("RGB", (4001, 100), "white")
    image.save(file_path)

    with pytest.raises(ValueError, match="4000 x 4000"):
        extract_text(file_path)


def test_pdf_page_limit(tmp_path, monkeypatch):

    file_path = tmp_path / "large.pdf"
    file_path.write_bytes(b"fake pdf")

    class FakePDF:

        pages = [None] * 21

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            return False

    monkeypatch.setattr(
        "extractor.text_extractor.pdfplumber.open",
        lambda path: FakePDF()
    )

    with pytest.raises(ValueError, match="20 pages"):
        extract_text(file_path)