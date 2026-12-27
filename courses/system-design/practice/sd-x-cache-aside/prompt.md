# Build a cache with an expiry

Write a small in-process cache, like the one Seatly puts in front of its event pages:

- `Cache(loader, ttl, clock)`: `loader(key)` reads the value from the database, `ttl` is how many seconds an entry lives, and `clock()` returns the current time in seconds.
- `get(key)`: returns the cached value, or calls `loader(key)`, stores the result and returns it.
- `invalidate(key)`: forgets the key, so the next `get` loads it again. A key that is not cached is fine.

Rules:

- An entry stored at time `t` is valid while `clock() < t + ttl`. At exactly `t + ttl` it has expired.
- Reading an entry does not extend its life.
- `None` is a valid answer ("no such event"). A cached `None` is a hit and must not call the loader again.
- If the loader raises, let the error through and store nothing.

```python
cache = Cache(load_event, ttl=60, clock=time.monotonic)
cache.get(1)          # calls load_event(1)
cache.get(1)          # answered from the cache
cache.invalidate(1)
cache.get(1)          # calls load_event(1) again
```
