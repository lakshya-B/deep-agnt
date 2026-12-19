def words(text):
    clean = "".join(char.lower() if char.isalnum() else " " for char in text)
    return clean.split()


def keyword_rank(chunks, question):
    query_words = set(words(question))
    scores = []
    for chunk in chunks:
        chunk_words = set(words(chunk["text"]))
        count = len(query_words & chunk_words)
        scores.append((chunk["id"], count))
    scores.sort(key=lambda x: x[1], reverse=True)
    return [chunk_id for chunk_id, count in scores]


def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for i, doc_id in enumerate(ranking):
            scores[doc_id] = scores.get(doc_id, 0) + (1 / (k + i + 1))
    return sorted(scores, key=lambda doc_id: scores[doc_id], reverse=True)


def hybrid_search(embedder, index, question, k=3):
    chunks = [e["chunk"] for e in index]
    id_to_chunk = {chunk["id"]: chunk for chunk in chunks}
    near_chunks = search(embedder, index, question, k * 3)
    ranking1 = [chunk["id"] for chunk in near_chunks]
    ranking2 = keyword_rank(chunks, question)
    ranked_ids = rrf([ranking1, ranking2])
    return [id_to_chunk[id] for id in ranked_ids[:k]]
