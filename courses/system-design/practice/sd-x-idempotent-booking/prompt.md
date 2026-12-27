# Make "create booking" safe to repeat

Write `create_booking(db, key, request, now) -> dict`. The client sends a unique `key` for each booking it means to make, and sends the **same key** when it retries.

```sql
CREATE TABLE bookings (
    id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, seat_id INTEGER NOT NULL UNIQUE);
CREATE TABLE idempotency_keys (
    key TEXT PRIMARY KEY, request TEXT NOT NULL, response TEXT NOT NULL, created_at INTEGER NOT NULL);
```

`request` is a dict such as `{"user_id": 7, "seat_id": 1}`. `now` is the time in seconds. Store the request and the response as JSON text.

Rules:

1. **New key:** insert the booking, store the key with the request, the response and `now`, and return `{"booking_id": <new id>, "user_id": ..., "seat_id": ...}`.
2. **Known key, same request:** return the stored response and create nothing. Two dicts with the same contents are the same request, whatever the order of their keys.
3. **Known key, different request:** raise `KeyConflict` and change nothing.
4. **Expired key:** a key lasts `KEY_TTL = 86_400` seconds. When `now - created_at >= KEY_TTL`, treat it as new and replace the stored row.
5. **All or nothing:** the booking and the key are saved in one transaction. If either insert fails, neither row stays, and the `sqlite3.IntegrityError` reaches the caller.
6. Leave no open transaction when you return or raise.

```python
create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, now=0)    # {"booking_id": 1, ...}
create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, now=30)   # the same dict, still one booking
create_booking(db, "k1", {"user_id": 7, "seat_id": 2}, now=60)   # raises KeyConflict
```
