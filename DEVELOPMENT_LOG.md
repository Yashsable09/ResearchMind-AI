# Development Log

## Day 1 - 24 Dec 2026
- Built: page-by-page PDF text extraction
- Files: app/pdf_loader.py, main.py
- Tested: 23-page paper, checked text of pages 1-2
- Errors: ImportError (function missing from pdf_loader.py), Git initialised in user folder
- Fixes: saved the function code, ran git init inside the project
- Next: text cleaning and chunking




## Day 2 - 28 Dec 2026
- Built: repeated header removal, text cleaning, overlapping chunks with page numbers
- Files: app/text_cleaner.py, app/chunker.py, main.py
- Tested: 23 pages gave 88 chunks; checked first 5 chunks
- Errors: entered a .pyc path instead of the PDF
- Fixes: used data/paper1.pdf
- Next: embeddings and similarity search