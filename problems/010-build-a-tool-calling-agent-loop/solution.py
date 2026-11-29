def run_agent(question, model, tools, max_turns=5):
    """Drive the model until it stops requesting tools.

    Return its final text, or None if max_turns is reached.
    """

    messages = [
        {"role": "user", "content": question}
    ]

    for turn in range(max_turns):

        response = model.messages.create(
            messages=messages,
            tools=tools.specs(),
            max_tokens=1024
        )

        messages.append({
            "role": "assistant",
            "content": [block.to_dict() for block in response.content]
        })

        if response.stop_reason == "end_turn":
            return response.text

        results = []

        for call in response.tool_calls:
            try:
                result = tools.call(call.name, call.input)

                results.append({
                    "type": "tool_result",
                    "tool_use_id": call.id,
                    "content": result,
                    "is_error": False
                })

            except ToolError as e:
                results.append({
                    "type": "tool_result",
                    "tool_use_id": call.id,
                    "content": str(e),
                    "is_error": True
                })

        messages.append({
            "role": "user",
            "content": results
        })

    return None
