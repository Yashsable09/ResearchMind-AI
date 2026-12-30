from pathlib import Path

from app.bm25_search import bm25_search, build_bm25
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
    bm25 = build_bm25(chunks)

    while True:
        question = input("\nAsk a question (Enter to quit): ").strip()
        if not question:
            break

        results = {
            "DENSE": search(question, chunks, embeddings),
            "BM25": bm25_search(question, chunks, bm25),
        }

        for name, found in results.items():
            print(f"\n===== {name} =====")
            if not found:
                print("No matches")
            for chunk, score in found:
                print(f"\n--- {chunk['id']} | score {score:.2f} ---")
                print(chunk["text"][:200])