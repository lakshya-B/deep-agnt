DONT_KNOW = "I don't know."


def grounded_answer(llm, question, context):
    """Answer only from `context`, or return DONT_KNOW."""
    if not context:
        return DONT_KNOW
        
    prompt = f"""Answer the user's question using ONLY the provided context.Do not use outside knowledge and do not guess.If the context does not contain the answer, reply with exactly:{DONT_KNOW}Context:{context}Question: {question}Answer:"""

    reply = llm.ask(prompt)

    if "don't know" in reply.lower():
        return DONT_KNOW

    return reply
