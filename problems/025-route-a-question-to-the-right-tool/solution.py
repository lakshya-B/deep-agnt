TOOLS = {
    "search": "Look up facts in the company knowledge base.",
    "calculate": "Do arithmetic and numeric conversions.",
    "weather": "Get the current weather for a city.",
}


def route(llm, question):
    """Return the name of the tool that should answer this question."""
    if not question or not question.strip():
        return "search"
    prompt = """
        You are a tool router. Select the most appropriate tool based on the
        user's question.

        Available tools:
        1. search: Search the company knowledge base for facts and information.
        2. calculate: Perform arithmetic and numerical conversions.
        3. weather: Retrieve current weather conditions and forecasts for a city.

        Rules:
        - Understand the user's intent before selecting a tool.
        - Choose the tool that best matches the question.
        - If no tool is relevant, return "search" as the tool.

        Reply with ONLY the tool name: search, calculate, weather.

        Question: {question}
        """.format(question=question)

    return llm.ask(prompt, max_tokens=20)
