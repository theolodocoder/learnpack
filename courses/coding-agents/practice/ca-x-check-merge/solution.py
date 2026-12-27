def check(merge_intervals):
    """Raise AssertionError when merge_intervals is wrong."""
    assert merge_intervals([(1, 3), (2, 5)]) == [(1, 5)], "overlapping"
    assert merge_intervals([(6, 8), (1, 2)]) == [(1, 2), (6, 8)], "out of order"
    assert merge_intervals([(1, 2), (2, 4)]) == [(1, 4)], "touching"
    assert merge_intervals([(1, 10), (2, 3)]) == [(1, 10)], "one inside another"
    assert merge_intervals([]) == [], "empty"

    bookings = [(6, 8), (1, 2)]
    merge_intervals(bookings)
    assert bookings == [(6, 8), (1, 2)], "the caller's list changed"
