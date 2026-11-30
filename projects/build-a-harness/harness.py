def tool_spec(name, description, properties=None, required=None):
    return {
        "name": name,
        "description": description,
        "input_schema": {
            "type": "object",
            "properties": {} if not properties else properties,
            "required" : [] if not required else required
        }
    }
