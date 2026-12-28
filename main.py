from pathlib import Path

from app.chunker import chunk_pages
from app.embedder import embed_texts, search
from app.pdf_loader import extract_pages
from app.text_cleaner import clean_pages

pdf_path = Path(input("Enter PDF path: ").strip().strip('"'))

if not pdf_path.is_file():
    print("File not found:", pdf_path)
elif pdf_path.suffix.lower() != ".pdf":
    print("Please enter a PDF file, not:", pdf_path.name)
else:
    chunks = chunk_pages(clean_pages(extract_pages(pdf_path)))
    print("Creating embeddings for", len(chunks), "chunks...")
    embeddings = embed_texts([chunk["text"] for chunk in chunks])

    while True:
        question = input("\nAsk a question (Enter to quit): ").strip()
        if not question:
            break

        for chunk, score in search(question, chunks, embeddings):
            print(f"\n--- Page {chunk['page']} | score {score:.2f} ---")
            print(chunk["text"][:300])