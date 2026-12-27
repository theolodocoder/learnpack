from solution import Balancer


def picks(balancer, count):
    return [balancer.pick() for _ in range(count)]


def test_takes_turns_in_order():
    got = picks(Balancer(["a", "b", "c"]), 6)
    assert got == ["a", "b", "c", "a", "b", "c"], f"Expected two full rounds, got {got}"


def test_skips_an_unhealthy_server():
    b = Balancer(["a", "b", "c"])
    b.set_health("b", False)
    got = picks(b, 4)
    assert got == ["a", "c", "a", "c"], f"b is unhealthy, so expected a, c, a, c, got {got}"


def test_a_recovered_server_gets_traffic_again():
    b = Balancer(["a", "b", "c"])
    b.set_health("b", False)
    picks(b, 3)   # a, c, a
    b.set_health("b", True)
    got = picks(b, 3)
    assert got == ["b", "c", "a"], f"b is healthy again and next in line, so expected b, c, a, got {got}"


def test_fails_open_when_every_server_is_unhealthy():
    b = Balancer(["a", "b"])
    b.set_health("a", False)
    b.set_health("b", False)
    got = picks(b, 4)
    assert got == ["a", "b", "a", "b"], f"With no healthy server, keep taking turns between all of them, got {got}"
