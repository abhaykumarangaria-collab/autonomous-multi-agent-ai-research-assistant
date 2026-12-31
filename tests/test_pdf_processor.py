
import pymupdf
import pytest

from research_assistant.services.pdf_processor import (
    calculate_file_hash,
    extract_text_from_pdf,
)


def create_test_pdf(path):
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 72), "Artificial Intelligence Research")
    document.save(path)
    document.close()


def test_extract_text_from_pdf(tmp_path):
    pdf_path = tmp_path / "research.pdf"
    create_test_pdf(pdf_path)

    result = extract_text_from_pdf(str(pdf_path))

    assert len(result) == 1
    assert result[0]["page"] == 1
    assert "Artificial Intelligence Research" in result[0]["text"]


def test_reject_non_pdf(tmp_path):
    file_path = tmp_path / "notes.txt"
    file_path.write_text("Not a PDF")

    with pytest.raises(ValueError, match="Only PDF"):
        extract_text_from_pdf(str(file_path))


def test_missing_pdf():
    with pytest.raises(FileNotFoundError):
        extract_text_from_pdf("missing.pdf")


def test_calculate_file_hash(tmp_path):
    pdf_path = tmp_path / "research.pdf"
    create_test_pdf(pdf_path)

    file_hash = calculate_file_hash(str(pdf_path))

    assert len(file_hash) == 64
    assert file_hash == calculate_file_hash(str(pdf_path))
