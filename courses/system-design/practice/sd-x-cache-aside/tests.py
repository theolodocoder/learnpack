from solution import Cache


class Setup:
    """A cache with a clock you can move and a loader that records its calls."""

    def __init__(self, data, ttl=60):
        self.now, self.calls, self.data = 0, [], data
        self.cache = Cache(self.load, ttl, lambda: self.now)

    def load(self, key):
        self.calls.append(key)
        if isinstance(self.data[key], Exception):
            raise self.data[key]
        return self.data[key]


def test_a_second_read_does_not_call_the_loader():
    s = Setup({1: "Jazz night", 2: "Book fair"})
    got = [s.cache.get(1), s.cache.get(1), s.cache.get(2)]
    assert got == ["Jazz night", "Jazz night", "Book fair"], f"Wrong values: {got}"
    assert s.calls == [1, 2], f"The loader should run once per key, but it ran for {s.calls}"


def test_an_entry_expires_exactly_at_its_ttl():
    s = Setup({1: "old"})
    s.cache.get(1)
    s.data[1] = "new"
    s.now = 59
    assert s.cache.get(1) == "old", "At 59 seconds the entry is still valid"
    s.now = 60
    assert s.cache.get(1) == "new", "At exactly 60 seconds the entry has expired. Reading it must not extend its life"


def test_invalidate_forces_a_reload():
    s = Setup({1: "old"})
    s.cache.invalidate(1)   # nothing cached yet: should not fail
    s.cache.get(1)
    s.data[1] = "new"
    s.cache.invalidate(1)
    got = s.cache.get(1)
    assert got == "new", f"After invalidate the next read should load again, got {got!r}"


def test_a_cached_none_is_a_hit():
    s = Setup({404: None})
    assert s.cache.get(404) is None and s.cache.get(404) is None, "Both reads should return None"
    assert s.calls == [404], f"None is a real answer, so the loader should run once. It ran {len(s.calls)} times"


def test_a_failed_load_is_not_stored():
    s = Setup({1: ConnectionError("db down")})
    try:
        s.cache.get(1)
        raise AssertionError("The loader's error should reach the caller")
    except ConnectionError:
        pass
    s.data[1] = "back"
    got = s.cache.get(1)
    assert got == "back", f"Once the database is back the next read should work, got {got!r}"
