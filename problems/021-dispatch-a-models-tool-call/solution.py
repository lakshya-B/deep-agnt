def dispatch(response, registry):
    """Run every tool call in a response and return one result per call."""
    tools_to_call = response.tool_calls
    output = []
    for tool in tools_to_call:
        try:
            answer = registry.call(tool.name, tool.input)
            output.append({
                "tool_use_id": tool.id,
                "content": answer,
                "is_error": False
            })

        except ToolError as e:
            output.append({
                "tool_use_id": tool.id,
                "content": e,
                "is_error": True
            })
    return output
