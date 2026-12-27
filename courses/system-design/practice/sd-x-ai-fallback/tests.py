from solution import Overloaded, answer

Q = "When do doors open?"
FALLBACK = {"text": "See the event page.", "source": "fallback"}


class FakeLLM:
    def __init__(self, *outcomes):
        self.outcomes, self.calls = list(outcomes), 0

    def complete(self, question):
        self.calls += 1
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome


class Budget:
    def __init__(self, left):
        self.left, self.asked = left, 0

    def try_spend(self):
        self.asked += 1
        if self.left < 1:
            return False
        self.left -= 1
        return True


def ask(cache, budget, llm):
    return answer(Q, cache=cache, budget=budget, llm=llm, fallback=FALLBACK["text"])


def test_a_new_answer_is_returned_and_saved():
    cache, llm = {}, FakeLLM("At 6 pm.")
    got = ask(cache, Budget(5), llm)
    assert got == {"text": "At 6 pm.", "source": "llm"}, f"Expected the model's answer, got {got}"
    assert cache == {Q: "At 6 pm."}, f"The answer should be saved for next time, cache is {cache}"


def test_a_saved_answer_makes_no_call_and_spends_nothing():
    llm, budget = FakeLLM("new"), Budget(5)
    got = ask({Q: "At 6 pm."}, budget, llm)
    assert got == {"text": "At 6 pm.", "source": "cache"}, f"Expected the saved answer, got {got}"
    assert (llm.calls, budget.asked) == (0, 0), "A saved answer needs no AI call and no budget"


def test_over_budget_uses_the_fallback_without_a_call():
    cache, llm = {}, FakeLLM("At 6 pm.")
    got = ask(cache, Budget(0), llm)
    assert got == FALLBACK, f"Expected {FALLBACK}, got {got}"
    assert llm.calls == 0, "Over budget, so the model must not be called"
    assert cache == {}, "The fallback must not be saved as an answer"


def test_an_overloaded_model_uses_the_fallback_and_saves_nothing():
    cache, llm = {}, FakeLLM(Overloaded("busy"), "At 6 pm.")
    got = ask(cache, Budget(5), llm)
    assert got == FALLBACK, f"Expected {FALLBACK}, got {got}"
    assert llm.calls == 1, f"Call the model once, got {llm.calls} calls"
    assert cache == {}, "The fallback must not be saved as an answer"
    got = ask(cache, Budget(5), llm)
    assert got["source"] == "llm", f"The model works again, so the next question should reach it. Got {got}"


def test_an_unexpected_error_is_not_hidden():
    try:
        ask({}, Budget(5), FakeLLM(TypeError("bug in our code")))
    except TypeError:
        return
    raise AssertionError("A TypeError is a bug, so it should reach the caller. Catch only Overloaded")
