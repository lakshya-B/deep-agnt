def sentences(text):
    result = []
    start = 0

    for i, char in enumerate(text):
        if char in ".!?" and i + 1 < len(text) and text[i + 1].isspace():
            sentence = text[start:i + 1].strip()
            if sentence:
                result.append(sentence)
            start = i + 1

    last = text[start:].strip()
    if last:
        result.append(last)

    return result
