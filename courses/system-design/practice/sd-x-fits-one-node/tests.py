from solution import fits_one_node


def test_a_small_peak_fits():
    assert fits_one_node(120, 2700) is True, "120 is far below half of 2,700"


def test_a_peak_above_the_limit_does_not_fit():
    assert fits_one_node(1400, 2700) is False, "Half of 2,700 is 1,350, and 1,400 is above it"


def test_exactly_at_the_limit_fits():
    assert fits_one_node(1350, 2700) is True, "At the limit still counts as fitting"


def test_headroom_can_be_changed():
    assert fits_one_node(1400, 2700, headroom=0.8) is True, "80% of 2,700 is 2,160, so 1,400 fits"
    assert fits_one_node(700, 2700, headroom=0.25) is False, "25% of 2,700 is 675, so 700 does not fit"
