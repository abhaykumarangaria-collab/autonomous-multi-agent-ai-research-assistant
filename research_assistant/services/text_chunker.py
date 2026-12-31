def chunk_text(
    pages: list[dict],
    chunk_size: int = 800,
    overlap: int = 150,
) -> list[dict]:
    """
    Split extracted PDF pages into overlapping text chunks.

    Each chunk preserves its original page number.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size.")

    chunks = []

    for page_data in pages:
        page_number = page_data["page"]
        text = page_data["text"].strip()

        if not text:
            continue

        start = 0
        chunk_number = 1

        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunk_content = text[start:end].strip()

            if chunk_content:
                chunks.append({
                    "chunk_id": f"page-{page_number}-chunk-{chunk_number}",
                    "page": page_number,
                    "text": chunk_content,
                    "start_char": start,
                    "end_char": end,
                })

            if end == len(text):
                break

            start = end - overlap
            chunk_number += 1

    return chunks