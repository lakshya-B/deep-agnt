import json


def parse_model_json(reply):
    """Return the JSON object in a model's reply, or None if there isn't one."""
    try:
        start = reply.find('{')
        end = reply.rfind('}')
        if start == -1 or end == -1 or start > end:
            return None
        json_string = reply[start:end+1]
        return json.loads(json_string)
    except (json.JSONDecodeError, TypeError):
        return None
        
    
