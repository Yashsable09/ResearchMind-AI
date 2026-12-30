import re

from rank_bm25 import BM25Okapi

STOPWORDS = {"a", "an", "the", "is", "are", "of", "to", "in", "on", "and",
             "or", "what", "how", "does", "do", "i", "for", "with"}


def tokenize(text):
    words = re.findall(r"\w+", text.lower())
    return [word for word in words if word not in STOPWORDS]


def build_bm25(chunks):
    return BM25Okapi([tokenize(chunk["text"]) for chunk in chunks])


def bm25_search(question, chunks, bm25, top_k=3):
    scores = bm25.get_scores(tokenize(question))
    best = scores.argsort()[::-1][:top_k]

    return [(chunks[i], float(scores[i])) for i in best if scores[i] > 0]