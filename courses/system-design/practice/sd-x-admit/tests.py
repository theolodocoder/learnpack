from solution import admit


def waiting(*pairs):
    return [{"id": request_id, "priority": priority} for request_id, priority in pairs]


def test_critical_requests_go_first():
    got = admit(waiting(("a", "low"), ("b", "normal"), ("c", "critical")), 3)
    assert got == ["c", "b", "a"], f"Expected critical, normal, low, got {got}"


def test_arrival_order_is_kept_within_a_priority():
    got = admit(waiting(("z", "normal"), ("x", "critical"), ("a", "normal"), ("b", "critical")), 4)
    assert got == ["x", "b", "z", "a"], f"Expected ['x', 'b', 'z', 'a'], got {got}"


def test_low_priority_is_dropped_first():
    got = admit(waiting(("a", "low"), ("b", "critical"), ("c", "normal"), ("d", "critical")), 2)
    assert got == ["b", "d"], f"With room for 2, only the critical requests fit, got {got}"


def test_no_capacity_admits_nothing():
    got = admit(waiting(("a", "critical")), 0)
    assert got == [], f"Capacity 0 should give [], got {got}"


def test_spare_capacity_admits_everyone():
    got = admit(waiting(("a", "low"), ("b", "normal")), 10)
    assert got == ["b", "a"], f"There is room for both, got {got}"
