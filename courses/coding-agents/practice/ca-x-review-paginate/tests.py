from solution import paginate


def check(args, want):
    got = paginate(*args)
    assert got == want, f"paginate{args}: expected {want}, got {got}"


def test_page_one_starts_at_the_first_item():
    check(([1, 2, 3, 4, 5], 1, 2), [1, 2])
    check(([1, 2, 3, 4, 5], 2, 2), [3, 4])


def test_last_page_can_be_short():
    check(([1, 2, 3, 4, 5], 3, 2), [5])


def test_past_the_end_is_empty():
    check(([1, 2, 3, 4, 5], 4, 2), [])
    check(([], 1, 2), [])


def test_page_below_one_raises_value_error():
    for page in (0, -1):
        try:
            got = paginate([1, 2, 3], page, 2)
        except ValueError:
            continue
        raise AssertionError(f"page={page} should raise ValueError, got {got}")
