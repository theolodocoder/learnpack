# Choose what to drop when overloaded

Seatly can finish `capacity` more requests this second and more than that are waiting. Write `admit(requests, capacity) -> list[str]`, which returns the ids of the requests to serve.

Each request is a dict with an `id` and a `priority`, which is one of:

1. `"critical"`: checkout and payment
2. `"normal"`: browsing events
3. `"low"`: analytics and exports

Rules:

- Serve all critical requests before any normal one, and normal before low.
- Within one priority, keep the order of arrival (the order of the list).
- Return the ids in the order they will be served, and never more than `capacity`.
- A `capacity` of `0` gives `[]`.

```python
admit([{"id": "a", "priority": "low"}, {"id": "b", "priority": "critical"},
       {"id": "c", "priority": "normal"}], 2)   # ["b", "c"]
```
