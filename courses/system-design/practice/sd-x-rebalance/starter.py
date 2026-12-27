def rebalance(mapping, new_server) -> dict:
    """Give the new server its fair share of logical shards, moving as few as possible."""
    # TODO: work out how many shards the new server needs
    # TODO: take them one at a time from the fullest server
    return dict(mapping)


print(rebalance({0: "db1", 1: "db1", 2: "db1", 3: "db2", 4: "db2", 5: "db2"}, "db3"))
# want two shards on each server
