from solution import review_requirements

GOOD = {"id": "ok", "metric": "p95 latency", "target": 500, "unit": "ms"}


def test_a_complete_target_is_accepted():
    got = review_requirements([GOOD])
    assert got == [], f"A metric, a number and a unit can be tested, but you flagged {got}"


def test_flags_a_missing_none_or_blank_field():
    no_metric = {"id": "a", "target": 5, "unit": "ms"}
    none_target = {**GOOD, "id": "b", "target": None}
    blank_unit = {**GOOD, "id": "c", "unit": "  "}
    got = review_requirements([no_metric, none_target, blank_unit])
    assert got == ["a", "b", "c"], f"Each of these lacks one field, so expected ['a', 'b', 'c'], got {got}"


def test_a_target_of_zero_is_valid():
    got = review_requirements([{"id": "z", "metric": "seats sold twice", "target": 0, "unit": "seats"}])
    assert got == [], "0 is a number you can test. Check for None, not for a falsy value"


def test_words_are_not_a_target():
    got = review_requirements([{**GOOD, "id": "speed", "target": "fast"}])
    assert got == ["speed"], f"'fast' is not a number, so it should be flagged. Got {got}"


def test_keeps_input_order():
    bad = [{"id": "z"}, GOOD, {"id": "a"}, {"id": "m"}]
    got = review_requirements(bad)
    assert got == ["z", "a", "m"], f"Expected input order ['z', 'a', 'm'], got {got}"


def test_an_empty_list_gives_an_empty_list():
    got = review_requirements([])
    assert got == [], f"No targets means nothing to flag, got {got}"
