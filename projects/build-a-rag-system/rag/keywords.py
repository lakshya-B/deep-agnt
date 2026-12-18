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
