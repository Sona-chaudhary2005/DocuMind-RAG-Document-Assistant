
def split_text(text, chunk_size=500, overlap=50):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size
        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def split_pages(pages, chunk_size=500, overlap=50):

    all_chunks = []

    for page in pages:

        page_number = page["page_number"]
        text = page["text"]

        text_chunks = split_text(
            text,
            chunk_size=chunk_size,
            overlap=overlap
        )

        for chunk in text_chunks:

            all_chunks.append({
                "text": chunk,
                "page_number": page_number
            })

    return all_chunks
