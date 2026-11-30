from agents import Agent, Runner, function_tool


def build_agent(model = MODEL, model_settings = SETTINGS):
    """Return an Agent with both tools, structured output, and a step limit.

    Pass `model=MODEL` and `model_settings=SETTINGS` -- both are configured
    above, so you never have to pick a model or a provider.
    """
    @function_tool
    def search_orders(customer_id: str) -> str:
        """Search for orders belonging to a customer ID."""
        return ORDERS.get(customer_id, "No order found for this customer.")

    @function_tool
    def get_customer(customer_id: str) -> str:
        """Get the customer name using their customer ID."""
        return CUSTOMERS.get(customer_id, "Customer not found.")

    agent = Agent(
        name="Customer Support Agent",
        instructions=(
                    "You are a customer support agent. "
                    "Use search_orders to retrieve order details. "
                    "Use get_customer to retrieve customer names when needed. "
                    "Never guess or fabricate information. "
                    "If the requested information is found, set resolved to true. "
                    "Otherwise, set resolved to false. "
                    "Populate customer_id with the relevant customer ID when known."
                    "Your final response must conform to the SupportAnswer schema."
            ),
        tools=[search_orders, get_customer],
        output_type=SupportAnswer,
        model=model,
        model_settings=model_settings,
    )

    return agent

async def answer(question):
    """Run the agent and return the SupportAnswer."""
    agent = build_agent()

    result = await Runner.run(
        agent,
        question,
        max_turns=5
    )

    return result.final_output
