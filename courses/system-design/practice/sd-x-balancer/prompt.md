# Send traffic to healthy servers

Write a small load balancer as a class:

- `Balancer(servers)`: `servers` is a list of names. All start healthy.
- `set_health(name, ok)`: marks one server healthy (`True`) or unhealthy (`False`).
- `pick() -> str`: returns the server for the next request.

`pick()` works like this:

1. Remember a position in the list. It starts at the first server.
2. From that position, go through the list in order, wrapping round to the start, and take the first healthy server.
3. Move the position to just after the server you took.
4. If **every** server is unhealthy, "fail open": ignore health and take the server at the current position, then move on by one. A health check that fails everywhere is often wrong, and sending traffic somewhere beats refusing all of it.

```python
b = Balancer(["a", "b", "c"])
b.pick(), b.pick(), b.pick(), b.pick()   # "a", "b", "c", "a"
b.set_health("b", False)
b.pick(), b.pick()                       # "c", "a"
```
