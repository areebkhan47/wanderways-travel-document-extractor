import os
from pathlib import Path

import pdfplumber
import pytesseract

from PIL import Image, ImageEnhance, ImageFilter


# Security limits
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_PDF_PAGES = 20
MAX_IMAGE_WIDTH = 4000
MAX_IMAGE_HEIGHT = 4000


# Configurable Tesseract installation
TESSERACT_CMD = os.getenv("TESSERACT_CMD")

if TESSERACT_CMD:
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

else:
    default_path = Path(
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    if default_path.exists():
        pytesseract.pytesseract.tesseract_cmd = str(default_path)


def extract_text(file_path):

    file_path = Path(file_path)

    # Check file existence
    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    if not file_path.is_file():
        raise ValueError("Provided path is not a file.")

    # Check file size
    if file_path.stat().st_size > MAX_FILE_SIZE:
        raise ValueError(
            "Document exceeds the maximum file size of 10 MB."
        )

    extension = file_path.suffix.lower()

    try:

        # PDF extraction
        if extension == ".pdf":

            with pdfplumber.open(file_path) as pdf:

                if len(pdf.pages) > MAX_PDF_PAGES:
                    raise ValueError(
                        "PDF exceeds the maximum limit of 20 pages."
                    )

                pages_text = []

                for page in pdf.pages:

                    text = page.extract_text()

                    if text:
                        pages_text.append(text)

                document_text = "\n".join(pages_text)

                if not document_text.strip():
                    raise ValueError(
                        "PDF contains no readable text. "
                        "Scanned PDF OCR is not yet supported."
                    )

                return document_text

        # PNG image extraction
        elif extension == ".png":

            with Image.open(file_path) as image:

                # Check image dimensions before processing
                if (
                    image.width > MAX_IMAGE_WIDTH
                    or image.height > MAX_IMAGE_HEIGHT
                ):
                    raise ValueError(
                        "Image exceeds maximum dimensions "
                        "of 4000 x 4000 pixels."
                    )

                # Convert image to grayscale
                image = image.convert("L")

                # Increase resolution
                image = image.resize(
                    (image.width * 2, image.height * 2)
                )

                # Improve contrast
                image = ImageEnhance.Contrast(image).enhance(2)

                # Sharpen text
                image = image.filter(ImageFilter.SHARPEN)

                # Perform OCR
                text = pytesseract.image_to_string(
                    image,
                    lang="eng",
                    config="--psm 6"
                )

                if not text.strip():
                    raise ValueError(
                        "Image contains no readable text."
                    )

                return text

        else:
            raise ValueError(
                f"Unsupported document format: {extension}"
            )

    except (FileNotFoundError, ValueError):
        raise

    except Exception as error:
        raise RuntimeError(
            f"Could not read document: {error}"
        ) from error