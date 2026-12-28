from pathlib import Path

from app.chunker import chunk_pages
from app.pdf_loader import extract_pages
from app.text_cleaner import clean_pages

pdf_path = Path(input("Enter PDF path: ").strip().strip('"'))

if not pdf_path.is_file():
    print("File not found:", pdf_path)
else:
    pages = clean_pages(extract_pages(pdf_path))
    chunks = chunk_pages(pages)

    print("Total pages:", len(pages))
    print("Total chunks:", len(chunks))

    for chunk in chunks[:5]:
        print(f"\n--- {chunk['id']} (page {chunk['page']}) ---")
        print(chunk["text"])