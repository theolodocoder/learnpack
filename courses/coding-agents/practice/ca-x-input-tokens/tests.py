from solution import input_tokens


def check(turns, want):
    got = input_tokens(turns)
    assert got == want, f"{len(turns)} turn(s): expected {want}, got {got}"


def test_an_empty_session_sends_nothing():
    check([], 0)


def test_one_turn_sends_only_its_own_input():
    check([(100, 50)], 100)


def test_three_turns_send_the_history_each_time():
    check([(100, 50), (30, 10), (5, 999)], 100 + 180 + 195)


def test_one_long_session_costs_more_than_three_short_ones():
    check([(1000, 500)] * 30, 682500)
    check([(1000, 500)] * 10, 77500)
