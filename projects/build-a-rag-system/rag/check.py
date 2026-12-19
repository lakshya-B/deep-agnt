def sentences(text):
    result = []
    start = 0

    for i, char in enumerate(text):
        if char in ".!?" and i + 1 < len(text) and text[i + 1].isspace():
            sentence = text[start:i + 1].strip()
            result.append(sentence)
            start = i + 1

    last = text[start:].strip()
    if last:
        result.append(last)

    return result


def is_supported(model, sentence, sources):
    system = (
        "Determine whether the given sentence is supported by the provided sources. "
        "Reply with only YES or NO."
    )

    messages = [
        {
            "role": "user",
            "content": (
                f"Sources:\n{numbered(sources)}\n\n"
                f"Sentence: {sentence}"
            )
        }
    ]

    reply = ask_model(model, system, messages)

    return reply.strip().lower().startswith("yes")


def unsupported(model, answer, sources):
    if abstained(answer):
        return []

    return [sentence for sentence in sentences(answer) if not is_supported(model, sentence, sources)]
