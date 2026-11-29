def answer(question, documents, model, k=3):
    """Chunk, retrieve, build context, and ask the model."""

    # chunking
    chunks = []
    for document in documents:
        chunks.extend(chunk_document(document, 40, 10))
    if not chunks:
        return model.ask(question)

    #embedding
    documents_embed = embed(chunks)
    documents_norm = np.linalg.norm(documents_embed, axis=1, keepdims=True)
    norm_doc_embed = documents_embed / documents_norm
    question_embed = embed([question])
    question_norm = np.linalg.norm(question_embed, axis=1, keepdims=True)
    norm_question = question_embed / question_norm

    #retrieving
    output = []
    for idx, doc_embed in enumerate(norm_doc_embed):
        similarity = np.dot(norm_question[0], doc_embed)
        output.append((idx, similarity))
    #sort and topk
    output.sort(key=lambda x: -x[1])
    topk = output[:k]

    #building context
    context = ""
    for idx, _ in topk:
        context = "\n\n".join([context, chunks[idx]])

    #ask the model
    prompt = context + "\n\n" + question
    return model.ask(prompt)
