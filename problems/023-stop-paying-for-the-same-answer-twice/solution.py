from collections import OrderedDict

class CachedLLM:
    """Wraps a model and serves repeated prompts from memory."""

    def __init__(self, llm, max_entries=128):
        self.llm = llm
        self.max_entries = max_entries
        self.hits = 0
        self.cache = OrderedDict()

    def ask(self, prompt):
        clean_prompt = " ".join(prompt.lower().split())
        if clean_prompt in self.cache:
            self.hits += 1
            self.cache.move_to_end(clean_prompt)
            return self.cache[clean_prompt]
        response = llm.ask(prompt)

        if self.max_entries > 0:
            self.cache[clean_prompt] = response

            if len(self.cache) > self.max_entries:
                self.cache.popitem(last=False)

        return response


