import json

def validate_response(raw, schema):
    """Parse and validate a model's JSON reply against a {field: type} schema.

    Return the cleaned dict, or None if it cannot be trusted.

    raw -> json -
    schema -> dict (python map)
    invalid json -> none -> done
    raw converted to python should be a dict else none -> done
    only schema things should be returned -> done
    bool is not int -> done
    """
    try:
        json_dict = json.loads(raw)
        if type(json_dict) != dict:
            return None
        output = {}
        for key, val in schema.items():
            if key not in json_dict:
                return None
            current_val = type(json_dict[key])
            if current_val != val:
                return None
            output[key] = json_dict[key]

        return output
        
    except (json.JSONDecodeError, TypeError):
        return None
