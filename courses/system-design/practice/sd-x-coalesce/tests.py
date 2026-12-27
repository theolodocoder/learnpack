from solution import coalesce


class Loader:
    """Records its calls and fails for the keys you name."""

    def __init__(self, failing=()):
        self.calls, self.failing = [], failing

    def __call__(self, key):
        self.calls.append(key)
        if key in self.failing:
            raise RuntimeError(f"cannot load {key}")
        return f"event {key}"


def test_loads_each_key_once():
    loader = Loader()
    coalesce([(f"r{i}", i % 2) for i in range(100)], loader)
    assert sorted(loader.calls) == [0, 1], f"100 requests for 2 keys need 2 loads, got {len(loader.calls)}"


def test_every_request_gets_its_own_answer():
    got = coalesce([("r1", 7), ("r2", 8), ("r3", 7)], Loader())
    want = {"r1": {"ok": True, "value": "event 7"}, "r2": {"ok": True, "value": "event 8"},
            "r3": {"ok": True, "value": "event 7"}}
    assert got == want, f"Expected {want}, got {got}"


def test_a_failing_key_does_not_break_the_others():
    got = coalesce([("r1", 7), ("r2", 8), ("r3", 7)], Loader(failing=[7]))
    error = {"ok": False, "error": "cannot load 7"}
    want = {"r1": error, "r2": {"ok": True, "value": "event 8"}, "r3": error}
    assert got == want, f"Expected {want}, got {got}"


def test_a_failing_key_is_also_loaded_only_once():
    loader = Loader(failing=[7])
    coalesce([("r1", 7), ("r2", 7), ("r3", 7)], loader)
    assert loader.calls == [7], f"A struggling database should not be asked again for each request, got {len(loader.calls)} loads"


def test_an_empty_batch_gives_an_empty_dict():
    got = coalesce([], Loader())
    assert got == {}, f"Expected {{}}, got {got}"
