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
