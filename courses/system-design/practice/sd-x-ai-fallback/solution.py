class Overloaded(Exception):
    """The AI provider is too busy to answer."""


def answer(question, *, cache, budget, llm, fallback) -> dict:
    """A saved answer, a new AI answer, or the fallback."""
    if question in cache:
        return {"text": cache[question], "source": "cache"}
    if not budget.try_spend():
        return {"text": fallback, "source": "fallback"}
    try:
        text = llm.complete(question)
    except Overloaded:   # only the failure we planned for
        return {"text": fallback, "source": "fallback"}
    cache[question] = text
    return {"text": text, "source": "llm"}
