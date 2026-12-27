# Optional: a consistent-hash ring

This one is optional. It helps if you are preparing for interviews about infrastructure such as caches or databases. In most jobs you use a system that does this for you.

Picture the hash values as a circle. Each server sits at many points on it (**virtual nodes**), and a key belongs to the first server point at or after the key's own position. Adding a server takes over only the arcs just before its points, so most keys stay where they are.

Write:

- `HashRing(servers, vnodes=100)`: builds a ring with the named servers.
- `add(server)` and `remove(server)`: change the ring. The tests only add new servers and remove existing ones.
- `lookup(key) -> str`: the server for a key. On an empty ring, raise `LookupError`.

Rules:

- Use `ring_hash(text)` from the starter for every position.
- The points of a server are `ring_hash(f"{server}#{i}")` for `i` from `0` to `vnodes - 1`.
- A key belongs to the first point whose position is **at or after** `ring_hash(key)`. After the last point, wrap round to the first one.

```python
ring = HashRing(["db1", "db2", "db3"])
ring.lookup("event-42")   # always the same server
ring.add("db4")           # about a quarter of the keys move, all of them to db4
```

Hint: keep a sorted list of `(position, server)` and use the `bisect` module.
