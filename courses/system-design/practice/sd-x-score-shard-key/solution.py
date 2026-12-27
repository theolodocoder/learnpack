import zlib
from collections import Counter


def shard_of(value, shards) -> int:
    """The shard number for a value. The same in every run. Do not change."""
    return zlib.crc32(str(value).encode()) % shards


def score_key(rows, queries, key, shards) -> dict:
    """How evenly the key spreads rows, and which queries stay on one shard."""
    counts = Counter(shard_of(row[key], shards) for row in rows)
    return {
        "largest_share": max(counts.values()) / len(rows) if rows else 0.0,
        "single_shard_queries": [query["name"] for query in queries if key in query["filters"]],
    }
