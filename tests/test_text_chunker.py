import pytest

from research_assistant.services.text_chunker import chunk_text


def test_chunk_text_basic():
    pages = [
        {
            "page": 1,
            "text": "A" * 2000,
        }
    ]

    chunks = chunk_text(pages, chunk_size=800, overlap=150)

    assert len(chunks) == 3
    assert len(chunks[0]["text"]) == 800
    assert len(chunks[1]["text"]) == 800
    assert len(chunks[2]["text"]) == 700
    assert chunks[0]["page"] == 1


def test_chunk_overlap():
    pages = [
        {
            "page": 1,
            "text": "A" * 1000,
        }
    ]

    chunks = chunk_text(pages, chunk_size=800, overlap=150)

    assert chunks[0]["text"][-150:] == chunks[1]["text"][:150]


def test_preserve_page_numbers():
    pages = [
        {"page": 1, "text": "First page content."},
        {"page": 2, "text": "Second page content."},
    ]

    chunks = chunk_text(pages)

    assert chunks[0]["page"] == 1
    assert chunks[1]["page"] == 2


def test_skip_empty_pages():
    pages = [
        {"page": 1, "text": ""},
        {"page": 2, "text": "Useful content."},
    ]

    chunks = chunk_text(pages)

    assert len(chunks) == 1
    assert chunks[0]["page"] == 2


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_text([], chunk_size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text([], chunk_size=800, overlap=800)