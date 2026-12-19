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
