def build_rag(model, embedder, docs, max_words=80):
    chunks = chunk_docs(docs, max_words)
    index = build_index(embedder, chunks)
    return  {"model": model, "embedder": embedder, "index": index}
