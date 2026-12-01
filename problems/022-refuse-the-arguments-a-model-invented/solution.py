def checked_call(registry, name, arguments, schema):
    """Validate arguments against the schema, then call. Returns (ok, value).
        all values of schema["required"] should be present
        schema["properties"] are what we declared, others are guess
    """
    properties = schema["properties"]
    required = schema["required"]
    type_map = {
        "number" : [float, int],
        "string" : [str],
        "boolean" : [bool]
    }
    current_fields = []

    for key, value in arguments.items():
        if key not in properties:
            return (False, f"{key} is not in properties")
        else:
            current_fields.append(key)
            required_type = type_map[schema["properties"][key]["type"]]
            if type(value) not in required_type:
                return (False, f"argument {key} must be a {required_type}")
    
    for key in required:
        if key not in current_fields:
            return (False, f"argument {key} is not present which is required")

    return (True, registry.call(name, arguments))
