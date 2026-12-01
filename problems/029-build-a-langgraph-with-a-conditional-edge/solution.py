def build_graph():
    """Return a compiled LangGraph that loops `work` then runs `finish`."""
    builder = StateGraph(State)
    def log_entry(state: State) -> dict:
        return {"log": ["work"], "count": state.get("count", 0) + 1}
    def finish_log(state: State) -> dict:
        return {"log": ["finish"], "count": state.get("count", 0)}
    def should_continue(state:State) -> str:
        if state["count"] < 3:
            return "log"
        return "finish"
    builder.add_node("log", log_entry)
    builder.add_node("finish", finish_log)
    builder.add_edge(START, "log")
    builder.add_conditional_edges("log", should_continue,["log", "finish"])
    builder.add_edge("finish", END)
    return builder.compile()
