def classify(llm, text):
    """Ask the model for a sentiment label: positive, negative, or neutral."""
    prompt = f"""Classify the sentiment of the following text as exactly one of:positive, negative, or neutral.Return ONLY the sentiment label. No explanation.Text: {text}"""
    return llm.ask(prompt).strip().lower()

def evaluate(llm, cases, classify):
    """Run every case and report total, correct, accuracy and failures."""
    total = len(cases)
    correct = 0
    failures = []

    for text, expected in cases:
        try:
            got = classify(llm, text)

            if str(got).strip().lower() == str(expected).strip().lower():
                correct += 1
            else:
                failures.append((text, expected, got))

        except Exception:
            failures.append((text, expected, None))

    accuracy = round(correct / total, 3) if total else 0.0

    return {
        "total": total,
        "correct": correct,
        "accuracy": accuracy,
        "failures": failures
    }
