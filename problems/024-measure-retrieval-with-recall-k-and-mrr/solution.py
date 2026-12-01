def recall_at_k(retrieved, relevant, k):
    """Fraction of relevant documents appearing in the top k."""
    denominator = len(relevant)
    if not denominator:
        return 0.0 
    numerator = len(relevant.intersection(retrieved[:k]))
    return numerator/denominator


def mrr(runs):
    """Mean reciprocal rank over (retrieved, relevant) pairs."""
    ranks = []
    for retrieved, relevant in runs:
        found = False
        for idx, doc in enumerate(retrieved, start=1):
            if doc in relevant:
                ranks.append(1/idx)
                found = True
                break
        if not found:
            ranks.append(0)
    return sum(ranks)/len(ranks)
