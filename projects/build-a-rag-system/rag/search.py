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
    scores = []
    for item in index:
        similarity = cosine(item["vector"], vector)
        scores.append((similarity, item["chunk"]))
    scores.sort(key=lambda x: x[0], reverse=True)
    return [chunk for score, chunk in scores[:k]]


def search(embedder, index, question, k=3):
    vector = embed_texts(embedder, [question])[0]
    return nearest(index, vector, k)
