def handle(request):
    method = request["method"]
    request_id = request["id"]
    response = {
        "jsonrpc": "2.0",
        "id": request_id
    }

    if method == "initialize":
        response["result"] = SERVER_CAPABILITIES

    elif method == "tools/list":
        response["result"] = {"tools": TOOLS}

    else:
        response["error"] = {
            "code": -32601,
            "message": "Method not found"
        }

    return response
