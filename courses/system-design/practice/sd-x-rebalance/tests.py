from collections import Counter

from solution import rebalance


def balanced(shards, servers):
    """db1 holds the first block of shards, db2 the next block, and so on."""
    return {shard: f"db{shard * servers // shards + 1}" for shard in range(shards)}


def moved(before, after):
    return [shard for shard in before if after.get(shard) != before[shard]]


def test_no_logical_shard_is_lost():
    before = balanced(480, 4)
    after = rebalance(before, "db5")
    assert sorted(after) == list(range(480)), "The result should have the same 480 logical shards"


def test_every_server_ends_with_a_fair_share():
    for shards, servers in (480, 4), (10, 2), (11, 3), (100, 7):
        after = rebalance(balanced(shards, servers), "new")
        counts = Counter(after.values())
        sizes = [counts[f"db{i + 1}"] for i in range(servers)] + [counts["new"]]
        assert max(sizes) - min(sizes) <= 1, f"{shards} shards, {servers} servers plus one: counts are {sizes}"


def test_only_the_minimum_number_of_shards_moves():
    before = balanced(480, 4)
    after = rebalance(before, "db5")
    got = moved(before, after)
    assert len(got) == 96, f"480 shards over 5 servers means 96 moves, got {len(got)}"
    assert all(after[shard] == "db5" for shard in got), "Shards should only move to the new server"


def test_the_original_mapping_is_not_changed():
    before = balanced(12, 3)
    rebalance(before, "db4")
    assert before == balanced(12, 3), "Return a new dict and leave the input alone"


def test_fewer_shards_than_servers_moves_nothing():
    before = balanced(3, 3)
    after = rebalance(before, "db4")
    assert after == before, f"3 shards on 4 servers is already as even as it gets, got {after}"
