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
