from collections import Counter


def consistent_answer(llm, question, samples=5):
    """Ask `samples` times and return the most common normalised answer."""
    responses = []
    while llm.call_count < samples:
        response = llm.ask(question)
        responses.append(((response.strip()).rstrip(".")).lower())
    return Counter(responses).most_common(1)[0][0]

