def serve(messages):
    """Return responses for requests, and nothing for notifications."""
    responses = []
    for message in messages:
        method = message.get("method")
        if method == "ping":
            responses.append({"jsonrpc": "2.0", "id": message.get("id"), "result": {}})
        elif ("notifications" in method) or (message.get("id", -1) == -1) :
            continue
        else:
            responses.append({
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "error": {"code": -32601, "message": "Method not found"},
            })
    return responses
