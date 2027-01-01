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


## Day 3 - 28 Dec 2026
- Built: dense vector search (all-MiniLM-L6-v2), reference chunk filter
- Files: app/embedder.py, app/chunker.py, main.py, requirements.txt
- Tested: 3 questions; unrelated question scored 0.06 or lower
- Problem: reference entries appeared in top 3 results
- Fix: skip chunks with 2+ reference markers (88 to 82 chunks)
- Limitation: rule-based filter, checked on one paper only
- Next: BM25 keyword search


## Day 4 - 30 Dec 2026
- Built: BM25 keyword search, shown beside dense search
- Files: app/bm25_search.py, main.py, requirements.txt
- Tested: 3 questions on paper1.pdf
- Result: both ranked p8-c5 first for "monoculture risk"; top 3 did not overlap for financial stability
- Next: hybrid search with RRF

## Day 5 - 1 Jan 2027
- Built: hybrid search using Reciprocal Rank Fusion
- Files: app/hybrid.py, main.py
- Tested: monoculture and financial stability questions
- Result: correct definition ranked first; general page 6 chunks ranked above p8-c5 for stability
- Next: cross-encoder reranking