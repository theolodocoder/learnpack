# Add a server and move as little as possible

Seatly's data is split into many small **logical shards**, and a mapping says which server holds each one. Adding a server means moving a few logical shards and changing the mapping. Write `rebalance(mapping, new_server) -> dict`.

- `mapping` is a dict from logical shard number to server name, such as `{0: "db1", 1: "db2", 2: "db1", 3: "db2"}`.
- `new_server` is a name that is not in the mapping yet.
- Return a **new** dict. Do not change the one you were given.

Rules for the result:

- Every logical shard is still there, exactly once.
- Shard counts per server, including the new one, differ by **at most one**.
- Only shards that move to the new server change. Move as few as possible, which is `len(mapping) // number_of_servers_including_the_new_one`.

The mapping you get is already balanced: its counts differ by at most one. Which shards you move is up to you.

```python
rebalance({0: "db1", 1: "db1", 2: "db1", 3: "db2", 4: "db2", 5: "db2"}, "db3")
# for example {0: "db3", 1: "db1", 2: "db1", 3: "db3", 4: "db2", 5: "db2"}
```

Hint: move one shard at a time, always from the server that has the most.
