def ralph(llm, task_list, max_iterations=10):
    """Run one task per iteration against a fresh context until all are done."""
    state = {task: False for task in task_list}

    for _ in range(max_iterations):
        remaining = [task for task, done in state.items() if not done]

        if not remaining:
            break

        prompt = f"""Current task status:{state}Pick exactly one task from the unfinished tasks and complete it.Choose from: {remaining}Return only the task name that you completed."""

        completed_task = llm.ask(prompt, max_tokens=10)

        if completed_task in state and not state[completed_task]:
            state[completed_task] = True

    return state
