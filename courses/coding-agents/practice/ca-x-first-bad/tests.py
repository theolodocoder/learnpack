from solution import first_bad


def search(count, bad_from):
    calls = []

    def is_bad(commit):
        calls.append(commit)
        return commit >= bad_from

    return first_bad(list(range(count)), is_bad), len(calls)


def test_finds_the_commit_at_the_start_middle_and_end():
    for bad_from in (0, 1, 4, 6, 7):
        got, _ = search(8, bad_from)
        assert got == bad_from, f"8 commits, broken from {bad_from}: got {got}"


def test_works_with_a_single_commit():
    got, _ = search(1, 0)
    assert got == 0, f"The only commit is the bad one, got {got}"


def test_needs_at_most_ten_checks_for_1000_commits():
    for bad_from in (0, 1, 499, 500, 998, 999):
        got, calls = search(1000, bad_from)
        assert got == bad_from, f"Broken from {bad_from}: got {got}"
        assert calls <= 10, f"Broken from {bad_from}: used {calls} checks, the limit is 10"
