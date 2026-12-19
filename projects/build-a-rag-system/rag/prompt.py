def numbered(chunks):
    return "\n\n".join(f"[{i}] {chunk['text']}" for i, chunk in enumerate(chunks, start=1))


def fit(chunks, max_words):
    output = []
    curr = 0
    for chunk in chunks:
        chunk_len = len(chunk["text"].split())
        if output and curr + chunk_len > max_words:
            break
        output.append(chunk)
        curr += chunk_len
    return output


def rag_messages(question, chunks):
    system = (
        "Answer only using the numbered sources. "
        "Respond in one or two sentences. "
        "End each sentence with the source number it came from in square brackets [int]. "
        f"If the sources do not contain the answer, reply with exactly {NO_ANSWER} and nothing else."
    )

    return {
        "system": system,
        "messages": [
            {"role": "user", "content": f"{numbered(chunks)}\n\nQuestion: {question}"}
        ]
    }
