def check(merge_intervals):
    """Raise AssertionError when merge_intervals is wrong."""
    assert merge_intervals([(1, 3), (2, 5)]) == [(1, 5)]
    # TODO: add a case for each of the four bugs
