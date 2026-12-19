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
