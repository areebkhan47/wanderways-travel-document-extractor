from pathlib import Path
import pdfplumber


def extract_text(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    if file_path.suffix.lower() != ".pdf":
        raise ValueError(
            "Currently only PDF documents are supported."
        )

    try:
        with pdfplumber.open(file_path) as pdf:

            pages_text = []

            for page in pdf.pages:

                text = page.extract_text()

                if text:
                    pages_text.append(text)

            document_text = "\n".join(pages_text)

            if not document_text.strip():
                raise ValueError(
                    "PDF contains no readable text."
                )

            return document_text

    except Exception as error:
        raise RuntimeError(
            f"Could not read PDF: {error}"
        ) from error