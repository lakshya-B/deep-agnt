import numpy as np
import torch


def embed(sentences, tokenizer, model):
    """Return normalized sentence embeddings, shape (n, d), as a NumPy array."""

    batch_tokens = tokenizer(sentences, padding = True, truncation = True, return_tensors = "pt")

    with torch.no_grad():
        output = model(**batch_tokens).last_hidden_state

    mask = batch_tokens["attention_mask"].unsqueeze(-1)
    masked_embeddings = output * mask
    summed_embeddings = masked_embeddings.sum(dim=1)
    token_counts = mask.sum(dim=1).clamp(min=1)
    sentence_embeddings = summed_embeddings / token_counts

    sentence_embeddings = torch.nn.functional.normalize(sentence_embeddings, p=2, dim=1)
    
    return sentence_embeddings.cpu().numpy()
