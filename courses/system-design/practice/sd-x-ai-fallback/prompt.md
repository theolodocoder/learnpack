# Answer even when the AI cannot

Seatly answers questions about an event with an AI model. Write `answer(question, *, cache, budget, llm, fallback) -> dict`, which always gives the user something.

What you are given:

- `cache`: a dict from question to saved answer. Use the question exactly as it is.
- `budget.try_spend() -> bool`: `True` if this user may make one more AI call, and counts it.
- `llm.complete(question) -> str`: calls the model. It raises `Overloaded` (defined in the starter) when the provider is too busy.
- `fallback`: text to show when there is no AI answer, such as `"See the event page for details."`

Steps:

1. A saved answer is returned as `{"text": saved, "source": "cache"}`. It spends no budget and makes no call.
2. If `budget.try_spend()` is `False`, return `{"text": fallback, "source": "fallback"}` without calling the model.
3. Call the model once. On success, save the answer in `cache` and return `{"text": answer, "source": "llm"}`.
4. If the call raises `Overloaded`, return the fallback as in step 2. **Never save the fallback**, or everyone will keep seeing it.
5. Let any other exception through. It is a bug you want to see.
