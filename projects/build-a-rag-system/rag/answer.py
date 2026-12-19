def ask_model(model, system, messages, max_tokens=300):
    reply = model.chat(messages, system=system, max_tokens=max_tokens)
    return "".join(block["text"] for block in reply["content"] if block["type"] == "text").strip()


def citations(answer):
    source_set = set()
    length = len(answer)
    i = 0
    while i < length:
        if answer[i] == "[":
            num = ""
            i += 1
            while answer[i] != "]":
                num += answer[i]
                i += 1
            source_set.add(int(num))
        else:
            i += 1
    return sorted(source_set)
