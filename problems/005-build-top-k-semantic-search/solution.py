import numpy as np
import heapq

def top_k_search(query, documents, k):
    """Return the k most similar documents as [(index, score), ...], best first."""
    if k <= 0:
        return []

    similarities = cosine_similarity(query, documents)

    return heapq.nlargest(
        k,
        enumerate(similarities),
        key=lambda x: x[1]
    )
