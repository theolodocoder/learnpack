# Reserve a seat without selling it twice

Write `reserve_seat(db, seat_id, user_id) -> bool`. It gives a free seat to a user.

```sql
CREATE TABLE seats (id INTEGER PRIMARY KEY, label TEXT NOT NULL, held_by INTEGER)   -- NULL means free
```

Rules:

- If the seat is free, set `held_by` to `user_id`, commit, and return `True`.
- If anyone already holds it, including the same user, change nothing and return `False`.
- An unknown `seat_id` returns `False`.
- It must be safe when requests overlap. In one test, **a rival takes the seat right after any `SELECT` you run with `db.execute`**, just as another server could. Your function must then return `False` and leave the rival's hold alone.
- Leave no open transaction: commit (or use `with db:`) before you return.

```python
reserve_seat(db, 1, user_id=7)   # True
reserve_seat(db, 1, user_id=8)   # False, seat 1 still belongs to user 7
```

Hint: one `UPDATE` can check and change at the same time, and its cursor's `rowcount` says how many rows changed.
