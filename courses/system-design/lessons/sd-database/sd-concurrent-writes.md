# Stop two users buying the same seat

Ngozi and Kwame both open seat A1 and press Book in the same second. Both requests read "free". Both write their own name. The second write replaces the first, and Ngozi arrives at the show to find Kwame in the seat. Each request was correct alone. The bug is in how they overlap, and tests that send one request at a time will never show it.

## The gap between check and update

```text
time   Ngozi's request             Kwame's request
 1     SELECT: A1 is free
 2                                 SELECT: A1 is free
 3     UPDATE: A1 -> Ngozi
 4                                 UPDATE: A1 -> Kwame   (Ngozi is gone)
```

This is a **race condition**: the result depends on who runs first. It is called check-then-act, and it appears wherever code reads a value, decides, and then writes.

Putting both steps in a transaction does not fix it by itself. A **transaction** is a group of statements that all succeed or all fail. How much it sees of other transactions depends on its **isolation level**. Postgres uses Read Committed by default, where both `SELECT`s can still see the free seat. Stricter levels such as Serializable do catch this, by making one transaction fail, and then your code must retry it.

## The simplest fix: one conditional update

Let the database check and change in one statement, then ask how many rows changed.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE seats (id INTEGER PRIMARY KEY, label TEXT, held_by TEXT)")
db.execute("INSERT INTO seats VALUES (1, 'A1', NULL)")
db.commit()

def reserve(user):
    with db:   # commit at the end, or roll back on an error
        cur = db.execute("UPDATE seats SET held_by = ? WHERE id = 1 AND held_by IS NULL", (user,))
    return cur.rowcount == 1

print(reserve("Ngozi"))   # True
print(reserve("Kwame"))   # False
print(db.execute("SELECT held_by FROM seats").fetchone())   # ('Ngozi',)
```

The condition `held_by IS NULL` is part of the write. In Postgres, if two of these run together, the second waits for the first, checks the row again, finds it taken, and changes 0 rows. In SQLite only one connection can write at a time, so they run one after the other.

`rowcount` is the answer to "did I get it?". Ignoring it is the most common way to break this pattern.

This works for stock too: `UPDATE tickets SET left = left - 1 WHERE id = 5 AND left > 0`.

## Three other tools

**A unique constraint.** If a booking is a new row, `UNIQUE (seat_id)` lets one insert win and the other fail. Use it even when you also have another check, as a last line of defence.

**A version column.** This is for a person editing something over minutes, such as an event description. Each row has a `version`. The save says which version it was based on:

```sql
UPDATE event_pages SET description = 'Doors at 7', version = version + 1
WHERE event_id = 1 AND version = 3;
```

If somebody saved in between, the version is now 4, 0 rows change, and you tell the user to reload. This is called **optimistic locking**: assume there is no conflict, and detect it if there is. It suits data where conflicts are rare. When 500 people click one seat, 499 of them conflict, so a conditional update on the seat is simpler.

**A row lock.** Postgres can lock a row while you decide what to do with it:

```sql
BEGIN;
SELECT * FROM seats WHERE id = 1 FOR UPDATE;   -- others who want this row wait here
-- several checks and updates that must go together
COMMIT;
```

This is **pessimistic locking**. Use it when the decision needs several statements. Ordinary `SELECT`s are not blocked by it. SQLite has no `FOR UPDATE`.

| Situation | Tool |
|---|---|
| Claim one thing, take one from stock | conditional update |
| One row per something | unique constraint |
| A person edits a form for minutes | version column |
| Several related checks and writes | row lock |

## Keep transactions short

A lock is held until the transaction ends, and everybody who wants that row waits. So never call another service inside a transaction. If the payment provider takes 30 seconds, the row stays locked and a database connection stays busy for 30 seconds. A few of those and the whole app stops.

Use steps instead:

```text
1. transaction: hold the seat for 10 minutes   (short)
2. charge the card                             (no transaction open)
3. transaction: mark the booking as paid       (short)
```

The hold has an expiry time, so an abandoned checkout frees the seat again. Add it to the condition: `WHERE id = 1 AND (held_by IS NULL OR hold_until < now())`. If step 2 gives no clear answer, you need the ideas in "Make repeats harmless".

## Common mistakes

- **Believing that `BEGIN` ... `COMMIT` is enough.** At the default level two transactions can read the same "free" seat.
- **Not checking `rowcount`.** The update changed nothing, and the user still sees "Booked!".
- **A lock in the app's memory.** It works with one server and fails as soon as you add a second.
- **Calling an API while holding a lock.** Someone else's slow day becomes your outage.

## Remember

- Check-then-act can sell a seat twice, even inside a transaction.
- Put the condition in the `UPDATE` and read `rowcount`.
- Use a version column for slow human edits, a unique constraint as the final guard, and a row lock for several steps.
- Keep transactions short, with no outside calls inside.
