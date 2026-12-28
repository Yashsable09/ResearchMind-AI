import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_texts(texts):
    return model.encode(texts, normalize_embeddings=True)


def search(question, chunks, embeddings, top_k=3):
    question_vector = embed_texts([question])[0]
    scores = embeddings @ question_vector
    best = np.argsort(scores)[::-1][:top_k]

    return [(chunks[i], float(scores[i])) for i in best]