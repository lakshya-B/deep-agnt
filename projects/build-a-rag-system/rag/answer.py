def ask_model(model, system, messages, max_tokens=300):
    reply = model.chat(messages, system=system, max_tokens=max_tokens)
    return "".join(block["text"] for block in reply["content"] if block["type"] == "text").strip()


import re
def citations(answer):
    return sorted(set(int(num) for num in re.findall(r"\[(\d+)\]", answer)))


def cited_chunks(chunks, answer):
    output = []
    cites = citations(answer)
    chunk_len = len(chunks)
    for cite in cites:
        if 1 <= cite <= chunk_len:
            output.append(chunks[cite - 1])
    return output


def answer_question(model, embedder, index, question, k=3):

    retrieved = hybrid_search(embedder, index, question, k)

    kept = fit(retrieved, CONTEXT_WORDS)

    prompt = rag_messages(question, kept)

    answer = ask_model(model, prompt["system"], prompt["messages"])

    return {"answer": answer, "sources": cited_chunks(kept, answer)}


def abstained(answer):
    normalize = lambda s: s.strip().removesuffix(".").strip().lower()
    return normalize(answer) == normalize(NO_ANSWER)


def answer_or_abstain(model, embedder, index, question, k=3):
    result = answer_question(model, embedder, index, question, k)
    if abstained(result["answer"]):
        return {"answer": NO_ANSWER, "sources": []}
    return result
