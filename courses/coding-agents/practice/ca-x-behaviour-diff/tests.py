from solution import behaviour_diff


def check(old, new, inputs, want):
    got = behaviour_diff(old, new, inputs)
    assert got == want, f"Expected {want}, got {got}"


def test_identical_behaviour_returns_nothing():
    check(lambda a, b: a + b, lambda a, b: b + a, [(1, 2), (0, 0)], [])


def test_catches_changed_values_in_input_order():
    check(lambda x: (x + 1) // 2, lambda x: round(x / 2), [(5,), (4,), (1,)], [(5,), (1,)])


def test_catches_a_changed_exception_type():
    check(lambda d, k: d[k], lambda d, k: list(d)[9], [({}, "a")], [({}, "a")])


def test_catches_an_error_that_became_a_return_value():
    def swallow(text):
        try:
            return int(text)
        except ValueError:
            return "ValueError"

    check(int, swallow, [("7",), ("x",)], [("x",)])


def test_same_exception_type_is_not_a_difference():
    def strict(text):
        raise ValueError("another message")

    check(int, strict, [("x",)], [])
