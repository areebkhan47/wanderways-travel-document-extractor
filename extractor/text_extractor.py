from pathlib import Path

import pdfplumber
import pytesseract

from PIL import Image, ImageEnhance, ImageFilter


# Windows Tesseract installation path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    extension = file_path.suffix.lower()

    try:

        # PDF extraction
        if extension == ".pdf":

            with pdfplumber.open(file_path) as pdf:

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

        # PNG image extraction using OCR
        elif extension == ".png":

            with Image.open(file_path) as image:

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