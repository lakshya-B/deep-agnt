def paragraphs(text):
    lines = text.split("\n")
    return [line.strip() for line in lines if line.strip()]


def pack(paras, max_words):
    chunks = []
    curr_para = ""
    for para in paras:
        para_length = len(para.split())
        if not curr_para:
            curr_para = para
        elif len((curr_para + " " + para).split()) <= max_words:
            curr_para += " " + para
        else:
            chunks.append(curr_para)
            curr_para = para
    if curr_para:
        chunks.append(curr_para)
    return chunks


def chunk_docs(docs, max_words=80):
    output = []
    for key, text in docs.items():
        paras = paragraphs(text)
        chunks = pack(paras, max_words)
        count = 0
        while count < len(chunks):
            output.append({"id":f"{key}:{count}", "doc": key, "text": chunks[count]})
            count += 1
    return output
