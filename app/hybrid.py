def rrf_fuse(result_lists, top_k=3, k=60):
    scores = {}
    found = {}

    for results in result_lists:
        for rank, (chunk, _) in enumerate(results, start=1):
            chunk_id = chunk["id"]
            scores[chunk_id] = scores.get(chunk_id, 0) + 1 / (k + rank)
            found[chunk_id] = chunk

    best = sorted(scores, key=scores.get, reverse=True)[:top_k]
    return [(found[i], scores[i]) for i in best]