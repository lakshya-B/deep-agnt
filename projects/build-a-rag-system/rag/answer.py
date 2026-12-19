def ask_model(model, system, messages, max_tokens=300):
    reply = model.chat(messages, system=system, max_tokens=max_tokens)
    return "".join(block["text"] for block in reply["content"] if block["type"] == "text").strip()
