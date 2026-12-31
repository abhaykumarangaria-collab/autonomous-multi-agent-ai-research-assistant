
import hashlib
from pathlib import Path

import pymupdf


MAX_PDF_SIZE = 20 * 1024 * 1024  # 20 MB
MAX_PAGES = 200


def extract_text_from_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF while preserving page numbers.

    Returns:
        A list of dictionaries containing page number and text.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF file not found: {path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    if path.stat().st_size > MAX_PDF_SIZE:
        raise ValueError("PDF file exceeds the 20 MB size limit.")

    pages = []

    try:
        with pymupdf.open(path) as document:
            if document.is_encrypted:
                raise ValueError("Encrypted PDFs are not supported.")

            if len(document) > MAX_PAGES:
                raise ValueError("PDF exceeds the 200-page limit.")

            for page_number, page in enumerate(document, start=1):
                text = page.get_text("text").strip()

                if text:
                    pages.append({
                        "page": page_number,
                        "text": text,
                    })

    except pymupdf.FileDataError as exc:
        raise ValueError("Invalid or corrupted PDF file.") from exc

    if not pages:
        raise ValueError(
            "No extractable text found. The PDF may contain scanned images."
        )

    return pages


def calculate_file_hash(file_path: str) -> str:
    """Calculate SHA-256 hash to identify duplicate documents."""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()
