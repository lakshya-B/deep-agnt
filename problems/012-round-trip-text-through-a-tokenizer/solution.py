def count_tokens(text):
    """Number of tokens, excluding any special tokens."""
    encoded_text = tokenizer.encode(text, add_special_tokens=False)
    return len(encoded_text)


def roundtrip(text):
    """Encode then decode, returning the original text."""
    encoded_text = tokenizer.encode(text, add_special_tokens=False)
    decoded_text = tokenizer.decode(encoded_text, skip_special_tokens=True)
    return decoded_text


def token_strings(text):
    """The individual tokens, in order, as strings."""
    encoded_text = tokenizer.encode(text, add_special_tokens=False)
    return tokenizer.convert_ids_to_tokens(encoded_text)


