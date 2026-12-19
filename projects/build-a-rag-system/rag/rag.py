def build_rag(model, embedder, docs, max_words=80):
    chunks = chunk_docs(docs, max_words)
    index = build_index(embedder, chunks)
    return  {"model": model, "embedder": embedder, "index": index}


def rag(system, question, k=3):
    result = answer_or_abstain(system["model"],system["embedder"],system["index"],question,k)

    if abstained(result["answer"]):
        return {"answer": NO_ANSWER,"sources": [],"unsupported": []}

    unsupported_sentences = unsupported(system["model"],result["answer"],result["sources"])

    return {"answer": result["answer"],"sources": result["sources"],"unsupported": unsupported_sentences}
