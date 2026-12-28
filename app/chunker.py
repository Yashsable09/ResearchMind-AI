def split_text(text, size=800, overlap=150):
    pieces = []
    start = 0

    while start < len(text):
        end = min(start + size, len(text))

        if end < len(text):
            space = text.rfind(" ", start, end)
            if space > start:
                end = space

        pieces.append(text[start:end].strip())

        if end == len(text):
            break

        next_start = end - overlap
        if next_start <= start:
            next_start = end

        space = text.find(" ", next_start, end)
        start = space + 1 if space != -1 else next_start

    return pieces


def chunk_pages(pages):
    chunks = []

    for page in pages:
        for number, piece in enumerate(split_text(page["text"]), start=1):
            chunks.append({
                "id": f"p{page['page']}-c{number}",
                "page": page["page"],
                "text": piece,
            })

    return chunks