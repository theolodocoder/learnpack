from solution import first_block

STEPS = ["phishing email", "log in with stolen password", "read customer table", "copy data out"]
STOPS = {
    "mail filter": ["phishing email"],
    "passkeys": ["log in with stolen password"],
    "outbound filter": ["copy data out"],
}


def test_returns_the_step_a_control_stops():
    got = first_block(STEPS, ["passkeys"], STOPS)
    assert got == 1, f"passkeys stop step 1, got {got!r}"


def test_earliest_step_wins_whatever_the_control_order():
    for controls in (["outbound filter", "passkeys"], ["passkeys", "outbound filter"]):
        got = first_block(STEPS, controls, STOPS)
        assert got == 1, f"with controls {controls} the first step stopped is 1, got {got!r}"


def test_the_very_first_step_is_index_zero():
    got = first_block(STEPS, ["mail filter"], STOPS)
    assert got == 0, f"the mail filter stops step 0, got {got!r}"


def test_no_controls_means_none():
    got = first_block(STEPS, [], STOPS)
    assert got is None, f"no control is switched on, so the answer is None, got {got!r}"


def test_unknown_controls_are_ignored():
    got = first_block(STEPS, ["lucky charm", "outbound filter"], STOPS)
    assert got == 3, f"ignore the unknown control and use the other one, got {got!r}"
    got = first_block(STEPS, ["lucky charm"], STOPS)
    assert got is None, f"an unknown control stops nothing, got {got!r}"
