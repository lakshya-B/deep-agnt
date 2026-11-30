def format_chat(messages):
    """The prompt string, ready for the assistant to continue."""
    if tokenizer.chat_template is None:
        return "\n".join(f"{m['role']}: {m['content']}" for m in messages) + "\nassistant:"
    else:
        return tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)


def format_for_training(messages):
    """The full conversation including the assistant's reply."""
    if tokenizer.chat_template is None:
        return "\n".join(f"{m['role']}: {m['content']}" for m in messages)
    else:
        return tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=False)
    

