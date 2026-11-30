
def call_tool(request):
    """Handle an MCP tools/call request."""

    tool_name = request["params"]["name"]
    tool_inputs = request["params"].get("arguments", {})

    try:
        if tool_name not in HANDLERS:
            return {
                    "jsonrpc": "2.0",
                    "id": request["id"],
                    "error": {
                        "code": -32602,
                        "message": "Invalid params",
                        "data": f"Unknown tool: {tool_name}"
                            }
                     }
        handler = HANDLERS[tool_name]
        answer = handler(**tool_inputs)

        return {
            "jsonrpc": "2.0",
            "id": request["id"],
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": str(answer)
                    }
                ]
            }
        }

    except Exception as error:
        return {
            "jsonrpc": "2.0",
            "id": request["id"],
            "result": {
                "isError": True,
                "content": [
                    {
                        "type": "text",
                        "text": f"{type(error).__name__}: {error}"
                    }
                ]
            }
        }
