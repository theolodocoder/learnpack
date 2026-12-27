# Design tables that refuse bad data

Write `create_schema(db)`. It creates Seatly's three tables on an open `sqlite3` connection. Use these exact table and column names:

| Table | Columns |
|---|---|
| `events` | `id`, `title`, `price_kobo` |
| `seats` | `id`, `event_id`, `label` |
| `bookings` | `id`, `seat_id`, `user_id`, `price_paid_kobo` |

Each `id` is an `INTEGER PRIMARY KEY`. `title` and `label` are text; the rest are integers.

The database itself must enforce these rules, so that breaking one raises `sqlite3.IntegrityError`:

- Every column is required (no `NULL`).
- `price_kobo` and `price_paid_kobo` cannot be negative. `0` is allowed (free events).
- A seat must belong to an event that exists, and a booking to a seat that exists.
- One event cannot have two seats with the same `label`. Different events can.
- A seat can be booked only once.

There is no `users` table here, so `user_id` is a plain integer.

> **Note:** SQLite checks foreign keys only after `PRAGMA foreign_keys = ON`. The tests turn that on before calling your function. Postgres always checks them.
