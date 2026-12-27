# Will the connection pools fit?

Every Seatly app server keeps its own pool of open database connections. Write `pool_plan(servers, pool_size, max_connections, reserved, query_ms) -> dict` with three values:

- `total`: connections opened when every server's pool is full (`servers × pool_size`).
- `fits`: `True` when `total` is **at or below** `max_connections - reserved`. `reserved` is the number you keep free for migrations, backups and people.
- `max_qps`: the most queries per second those `total` connections can finish if each query holds a connection for `query_ms` milliseconds. One connection finishes `1000 / query_ms` queries per second.

Work out `max_qps` from `total` even when the plan does not fit. Do not round.

```python
pool_plan(servers=2, pool_size=5, max_connections=100, reserved=10, query_ms=20)
# {"total": 10, "fits": True, "max_qps": 500.0}
```
