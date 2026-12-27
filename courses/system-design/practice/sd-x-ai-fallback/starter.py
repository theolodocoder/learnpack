class Overloaded(Exception):
    """The AI provider is too busy to answer."""


def answer(question, *, cache, budget, llm, fallback) -> dict:
    """A saved answer, a new AI answer, or the fallback."""
    # TODO: follow the five steps
    return {"text": "", "source": ""}


class DemoLLM:
    def complete(self, question):
        return "Doors open at 6 pm."


class DemoBudget:
    def try_spend(self):
        return True


print(answer("When do doors open?", cache={}, budget=DemoBudget(), llm=DemoLLM(), fallback="See the event page."))
# want {'text': 'Doors open at 6 pm.', 'source': 'llm'}
