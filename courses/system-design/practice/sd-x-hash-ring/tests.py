from collections import Counter

from solution import HashRing, ring_hash

KEYS = [f"event-{i}" for i in range(5000)]


def placement(ring):
    return {key: ring.lookup(key) for key in KEYS}


def test_a_key_belongs_to_the_next_point_on_the_ring():
    ring = HashRing(["db1", "db2", "db3"], vnodes=2)
    points = sorted((ring_hash(f"{s}#{i}"), s) for s in ("db1", "db2", "db3") for i in range(2))
    for key, got in placement(ring).items():
        after = [server for position, server in points if position >= ring_hash(key)]
        want = after[0] if after else points[0][1]
        assert got == want, f"{key} should be on {want}, got {got!r}" + ("" if after else " (wrap round to the first point)")


def test_adding_a_server_moves_keys_only_to_it():
    ring = HashRing(["db1", "db2", "db3", "db4"])
    before = placement(ring)
    ring.add("db5")
    after = placement(ring)
    moved = [key for key in KEYS if before[key] != after[key]]
    assert 0.1 < len(moved) / len(KEYS) < 0.3, f"About 20% of keys should move, got {len(moved) / len(KEYS):.0%}"
    assert all(after[key] == "db5" for key in moved), "A key may only move to the new server"


def test_removing_the_server_puts_every_key_back():
    ring = HashRing(["db1", "db2", "db3"])
    before = placement(ring)
    ring.add("db4")
    ring.remove("db4")
    assert placement(ring) == before, "After adding and removing db4, every key should be where it started"


def test_virtual_nodes_spread_the_keys():
    counts = Counter(placement(HashRing(["db1", "db2", "db3", "db4"])).values())
    assert len(counts) == 4 and max(counts.values()) < 0.4 * len(KEYS), f"Expected about 1,250 keys on each of 4 servers, got {dict(counts)}"


def test_an_empty_ring_raises_lookup_error():
    try:
        HashRing([]).lookup("event-1")
    except LookupError:
        return
    raise AssertionError("A ring with no servers cannot answer, so lookup should raise LookupError")
