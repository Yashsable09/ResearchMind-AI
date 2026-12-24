from pathlib import Path

from app.pdf_loader import extract_pages

pdf_path = Path(input("Enter PDF path: ").strip().strip('"'))

if not pdf_path.is_file():
    print("File not found:", pdf_path)
else:
    pages = extract_pages(pdf_path)
    print("Total pages:", len(pages))

    for item in pages[:2]:
        print(f"\n--- Page {item['page']} ---")
        print(item["text"][:500])