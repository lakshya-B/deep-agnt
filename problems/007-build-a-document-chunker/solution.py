def chunk_document(text, chunk_size, overlap):
    """Split text into overlapping word chunks."""
    words = text.split()
    text_length = len(words)
    if text_length == 0:
        return []
    output = []
    index = 0
    while index+chunk_size < text_length:
        text_append = words[index: index+chunk_size]
        output.append(" ".join(text_append))
        index += (chunk_size - overlap)
    if index < text_length:
        output.append(" ".join(words[index:]))

    return output
