def rebalance(mapping, new_server) -> dict:
    """Give the new server its fair share of logical shards, moving as few as possible."""
    result = dict(mapping)
    shards_on = {}   # server -> its logical shards
    for shard, server in mapping.items():
        shards_on.setdefault(server, []).append(shard)
    for _ in range(len(mapping) // (len(shards_on) + 1)):
        fullest = max(shards_on, key=lambda server: len(shards_on[server]))
        result[shards_on[fullest].pop()] = new_server
    return result
