from solution import check


def correct(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def does_not_sort(intervals):
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def misses_touching(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def loses_longer(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], end)
        else:
            merged.append((start, end))
    return merged


def changes_input(intervals):
    intervals.sort()
    return correct(intervals)


def catches(version):
    try:
        check(version)
    except AssertionError:
        return True
    return False


def test_accepts_correct_code():
    try:
        check(correct)
    except AssertionError as error:
        raise AssertionError(f"Your check rejects a correct version. Recheck your expected values. {error}")


def test_catches_code_that_does_not_sort():
    assert catches(does_not_sort), "Try intervals that arrive out of order"


def test_catches_code_that_misses_touching_intervals():
    assert catches(misses_touching), "Try two intervals where one ends exactly where the next starts"


def test_catches_code_that_loses_a_longer_earlier_interval():
    assert catches(loses_longer), "Try a short interval inside a long one"


def test_catches_code_that_changes_the_callers_list():
    assert catches(changes_input), "Keep an unsorted list in a variable, call the function, then check the list"
