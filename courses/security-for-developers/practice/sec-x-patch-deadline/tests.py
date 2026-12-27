from solution import patch_deadline

Y, N = True, False


def check(rows):
    for exposed, kev, auto, total, want in rows:
        got = patch_deadline(exposed, kev, auto, total)
        assert got == want, (f"exposed={exposed}, in_kev={kev}, automatable={auto}, total_control={total}: "
                             f"want {want}, got {got!r}")


def test_all_four_yes_means_three_days():
    check([(Y, Y, Y, Y, 3)])


def test_exposed_and_known_exploited():
    check([(Y, Y, Y, N, 3), (Y, Y, N, Y, 3), (Y, Y, N, N, 14)])


def test_exposed_but_not_known_exploited():
    check([(Y, N, Y, Y, 3), (Y, N, Y, N, 14), (Y, N, N, Y, 14), (Y, N, N, N, 60)])


def test_internal_but_known_exploited():
    check([(N, Y, Y, Y, 3), (N, Y, Y, N, 14), (N, Y, N, Y, 14), (N, Y, N, N, 14)])


def test_internal_and_not_known_exploited():
    check([(N, N, Y, Y, 60), (N, N, Y, N, 60), (N, N, N, Y, None), (N, N, N, N, None)])
