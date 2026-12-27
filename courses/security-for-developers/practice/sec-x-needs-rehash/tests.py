from solution import needs_rehash


def record(iterations, algorithm="pbkdf2_sha256"):
    return f"{algorithm}${iterations}$00ff$aa11"


def test_an_older_lower_cost_needs_a_rehash():
    got = needs_rehash(record(100_000), 600_000)
    assert got is True, f"100,000 is below 600,000, got {got!r}"


def test_costs_are_compared_as_numbers():
    got = needs_rehash(record(90_000), 600_000)
    assert got is True, f"90,000 is below 600,000 (compare numbers, not text), got {got!r}"


def test_equal_or_higher_cost_is_fine():
    for cost in (600_000, 1_000_000):
        got = needs_rehash(record(cost), 600_000)
        assert got is False, f"{cost} is enough when the minimum is 600,000, got {got!r}"


def test_an_unknown_algorithm_needs_a_rehash():
    got = needs_rehash(record(600_000, "sha1"), 600_000)
    assert got is True, f"sha1 records must be replaced, got {got!r}"


def test_an_unreadable_record_needs_a_rehash():
    for stored in ("", "pbkdf2_sha256$600000", "pbkdf2_sha256$lots$00ff$aa11"):
        got = needs_rehash(stored, 600_000)
        assert got is True, f"{stored!r} can't be read, so return True, got {got!r}"
