import zlib


def shard_of(value, shards) -> int:
    """The shard number for a value. The same in every run. Do not change."""
    return zlib.crc32(str(value).encode()) % shards


def score_key(rows, queries, key, shards) -> dict:
    """How evenly the key spreads rows, and which queries stay on one shard."""
    # TODO: count the rows on each shard
    # TODO: find the queries that filter by the key
    return {"largest_share": 0.0, "single_shard_queries": []}


rows = [{"organiser_id": i, "day": "2026-12-27"} for i in range(1000)]
print(score_key(rows, [{"name": "daily report", "filters": ["day"]}], "day", 4))
# want {'largest_share': 1.0, 'single_shard_queries': ['daily report']}
