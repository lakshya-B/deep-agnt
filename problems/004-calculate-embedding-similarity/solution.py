import numpy as np


def cosine_similarity(query, documents):
    """Cosine similarity between a query vector and each document vector."""
    query_norm = np.linalg.norm(query)
    output = []
    for document in documents:
        document_norm = np.linalg.norm(document)
        if query_norm == 0 or document_norm == 0:
            output.append(0)
        else:
            dot_product = np.dot(query, document)/ (query_norm * document_norm)
            output.append(dot_product)
    
    return np.array(output)
    
