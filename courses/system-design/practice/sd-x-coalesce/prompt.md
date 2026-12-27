# One database read for many waiting requests

A popular event's cache entry has just expired and hundreds of requests for it arrive together. Write `coalesce(requests, loader) -> dict`, which answers the whole batch with **one load per distinct key**.

- `requests` is a list of `(request_id, key)` pairs that are all waiting now.
- `loader(key)` returns the value, or raises an exception.
- Return a dict from each `request_id` to its result:
  - success: `{"ok": True, "value": value}`
  - failure: `{"ok": False, "error": str(exception)}`

Rules:

- Call the loader once per distinct key, **including keys that fail**.
- One failing key must not affect requests for other keys.
- An empty batch gives `{}`.

```python
coalesce([("r1", 7), ("r2", 7), ("r3", 8)], load_event)
# load_event runs for 7 and for 8, once each
# {"r1": {"ok": True, "value": ...}, "r2": {...}, "r3": {...}}
```

This is the idea without threads. In a real server the later requests wait on a lock or a shared future while the first one loads.
