def norm(a):
    sq_sum = 0
    for i in a:
        sq_sum += i * i
    return (sq_sum) ** (0.5)

def cosine(a, b):
    if not a or not b:
        return 0.0
    norm_a = norm(a)
    norm_b = norm(b)
    if not norm_a or not norm_b:
        return 0.0
    dot = 0
    for i in range(len(a)):
        dot += a[i] * b[i]
    return (dot)/(norm_a * norm_b)


def embed_texts(embedder, texts):
    if not texts:
        return []
    return embedder.embed(texts)


def build_index(embedder, chunks):
    texts = [chunk["text"] for chunk in chunks]
    vectors = embed_texts(embedder, texts)
    output = []
    for chunk, vector in zip(chunks, vectors):
        output.append({"chunk": chunk, "vector": vector})
    return output


def nearest(index, vector, k=3):
    scores = {}
    for chunk in index:
        similarity = cosine(chunk["vector"], vector)
        scores[chunk["chunk"]] = similarity
    near_vectors = sorted(scores, key=scores.get, reverse=True)
    return near_vectors if len(near_vectors)<k else near_vectors[:k]
