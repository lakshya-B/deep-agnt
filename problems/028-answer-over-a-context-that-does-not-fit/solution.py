NOTHING_FOUND = "NOTHING FOUND"

def recursive_answer(llm, question, context, max_depth=2, chunk_chars=1200):
    """Answer a question over a context too large for a single call."""

    if len(context) <= chunk_chars or max_depth <= 0:
        prompt = f"""Answer the question using ONLY the provided context.If the answer is absent, reply with exactly "{NOTHING_FOUND}".Do not use outside knowledge or guess.Context:{context}Question: {question}"""
        return llm.ask(prompt, max_tokens=200)

    paragraphs = context.split("\n\n")
    chunks = []
    current = ""

    for paragraph in paragraphs:
        if len(current) + len(paragraph) + 2 <= chunk_chars:
            current = f"{current}\n\n{paragraph}" if current else paragraph
        else:
            if current:
                chunks.append(current)
            current = paragraph

    if current:
        chunks.append(current)

    partials = [recursive_answer(llm, question, chunk, max_depth - 1, chunk_chars) for chunk in chunks]


    useful_partials = [p for p in partials if NOTHING_FOUND not in p.upper()]

    if not useful_partials:
        return NOTHING_FOUND

    prompt = f"""Answer the question using ONLY the information in the partial answers.Do not invent or assume missing information.If the answer is absent, reply with exactly "{NOTHING_FOUND}".Partial answers:{useful_partials}Question: {question}"""
    return llm.ask(prompt, max_tokens=200)
