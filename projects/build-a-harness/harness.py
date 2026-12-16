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


def tool_specs():
    return [
        {"name": "list_files",
         "description": "List all files in the project directory.",
         "input_schema":{
            "type" : "object",
            "properties" : {},
            "required" : []
                        }
         },
        {"name": "read_file",
        "description": "Read the contents of a file at the given path.",
        "input_schema":{
            "type" : "object",
            "properties" : {
                "path": {
                    "type": "string",
                    "description": "path to read from"
                }
            },
            "required" : ["path"]
                       }
        },
        {"name": "write_file",
        "description": "Write the complete content to the file at the given path, replacing its existing contents; ensure changes are consistent with tests/.",
        "input_schema":{
            "type" : "object",
            "properties" : {
                "path": {
                    "type": "string",
                    "description": "path to write to"
                },
                "content" : {
                    "type": "string",
                    "description": "text to be written"
                }
            },
            "required" : ["path", "content"]
                        }
        },
        {"name": "grep",
        "description": "Search for occurrences of a pattern across project files.",
        "input_schema":{
            "type" : "object",
            "properties" : {
                "pattern": {
                    "type": "string",
                    "description": "pattern you are searching for"
                }
            },
            "required" : ["pattern"]
                        }
        },
        {"name": "run_tests",
        "description": "Run the project's test suite and return the results.",
        "input_schema":{
            "type" : "object",
            "properties" : {},
            "required" : []
                        }
        }
    ]


def format_tests(result):
    summary = result["summary"]
    failures = result["failures"]
    if failures:
        formatted_failures = "\n  ".join([failure for failure in failures])
        return f"{summary}\n  {formatted_failures}"
    return f"{summary}"


def run_tool(workspace, name, arguments):
    if name == "list_files":
        return "\n".join(workspace.list())
    elif name == "read_file":
        return workspace.read(arguments["path"])
    elif name == "write_file":
        return workspace.write(arguments["path"], arguments["content"])
    elif name == "grep":
        return "\n".join(workspace.grep(arguments["pattern"])) if workspace.grep(arguments["pattern"]) else "(no matches)"
    elif name == "run_tests":
        return format_tests(workspace.run_tests())
    else:
        raise ValueError(f"unknown tool '{name}'; the tools are list_files, read_file, write_file, grep, run_tests")


def guard_write(path):
    parts = path.split("/")

    if "tests" in parts:
        return f"refused: {path} is under tests/, and the tests are not yours to change"


def call_tool(workspace, block):
    if block["name"] == "write_file":
        msg = guard_write(block["input"]["path"])
        if msg:
            return (msg, True)
    try:
        reply = run_tool(workspace, block["name"], block["input"])
        return (reply, False)
    except Exception as e:
        return (f"{type(e).__name__ }: {str(e)}", True)


def tool_result(block, content, is_error=False):
    return {"type": "tool_result", "tool_use_id": block["id"], "content": str(content)} if not is_error else {"type": "tool_result", "tool_use_id": block["id"], "content": str(content), "is_error": True}


def system_prompt():
    return """
    Always read before changing any file.
    When modifying a file, send the complete contents of the file.
    Always run the tests after making changes.
    Never change anything under tests/.
    """


def open_conversation(task):
    return [{'role': 'user', 'content': task}]


def text_of(reply):
    user_content = []
    if "content" in reply:
        for item in reply["content"]:
            if item["type"] == "text":
                user_content.append(item["text"].strip())
    return "\n".join(user_content) if user_content else ""


def turn_results(workspace, reply):
    output = []
    for block in reply["content"]:
        if block["type"] == "tool_use":
            message, is_error = call_tool(workspace, block)
            output.append(tool_result(block, message, is_error))
        else:
            continue

    return {'role': 'user', 'content': output}


def run_coding_agent(task, model, workspace, max_turns=12):
    model.system = system_prompt()
    turn = 0
    messages = []
    while turn < max_turns:
        turn += 1
        messages.append(open_conversation(task)[0])
        reply = model.chat(messages, tools=tool_specs())
        if reply["stop_reason"] != "tool_use" and text_of(reply) == "":
            return f"The model stopped without an answer ( {reply} , stop_reason={reply["stop_reason"]})"
        if reply["stop_reason"] != "tool_use":
            return text_of(reply)
        messages.append({"role": "assistant", "content": reply["content"]})
        messages.append(turn_results(workspace, reply))
    
    return f"Stopped after {max_turns} turns without an answer."
