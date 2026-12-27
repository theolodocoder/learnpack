# Model data around rules and questions

Seatly's code checks that a seat is free before saving a booking. The check is correct and has tests. On launch night two servers run it at the same moment, both see a free seat, and both save. Now two people hold tickets for A1. A single word in the table definition, `UNIQUE`, would have refused the second one.

If you have not used SQL constraints before, the short version is that they are rules written into a table, and the database refuses any row that breaks them.

## Write the questions first

Tables exist to answer questions. List the top five before you design anything:

1. Which events match a search, newest first?
2. Which seats of event 42 are free?
3. What are the latest bookings of user 7?
4. Who booked seat 118, and what did they pay?
5. How much did event 42 earn?

Each one needs a path through your tables. If a question needs data you are not storing, you find out now and not after launch.

## Start with one fact in one place

**Normalised** means that each fact is stored once. The event's title lives in `events`. A booking points to a seat, and the seat points to the event.

```text
events             seats                 bookings
------             -----                 --------
id        <-----   event_id              id
title              id          <-----    seat_id
price_kobo         label                 user_id
                                         price_paid_kobo
```

If the title were copied to every booking, renaming the event would mean changing thousands of rows, and missing one would leave two different titles.

`price_paid_kobo` looks like a copy of `price_kobo`, but it is a separate fact. The event's price is what a ticket costs **now**. The booking's price is what this person **paid**. When the organiser raises the price tomorrow, old receipts must not change. Ask whether the value should change when the original does. If not, store it.

Copying data to speed up reading is called denormalising. Do it only when you have measured a slow read that an index cannot fix, because from then on you must keep the copies equal.

Money is stored as a whole number of the smallest unit (kobo, cents). Decimal fractions in ordinary floating-point numbers are not exact: in Python `0.1 + 0.2` is not `0.3`.

## Put rules in the database

| Rule | Constraint |
|---|---|
| Every booking has a buyer | `NOT NULL` |
| A price is never negative | `CHECK (price_kobo >= 0)` |
| A booking is for a real seat | `REFERENCES seats(id)`, a foreign key |
| One booking per seat | `UNIQUE` |

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")
db.execute("CREATE TABLE seats (id INTEGER PRIMARY KEY, label TEXT NOT NULL)")
db.execute("""CREATE TABLE bookings (
    id INTEGER PRIMARY KEY,
    seat_id INTEGER NOT NULL UNIQUE REFERENCES seats(id),
    user_id INTEGER NOT NULL)""")
db.execute("INSERT INTO seats VALUES (1, 'A1')")
db.execute("INSERT INTO bookings (seat_id, user_id) VALUES (1, 7)")

for seat_id in (1, 999):
    try:
        db.execute("INSERT INTO bookings (seat_id, user_id) VALUES (?, 8)", (seat_id,))
    except sqlite3.IntegrityError as error:
        print(error)
# UNIQUE constraint failed: bookings.seat_id
# FOREIGN KEY constraint failed
```

A check in your code still helps, because it gives a friendly message. But only the database sees every write from every server, script and late-night manual fix. When the insert fails, catch the error and answer "seat taken" with a 409.

> **Note:** SQLite checks foreign keys only after `PRAGMA foreign_keys = ON`, on each connection. Postgres always checks them, and is stricter about types: SQLite will store text in an `INTEGER` column unless the table is declared `STRICT`.

## Rules change, so plan for cancellations

With `UNIQUE` on `seat_id`, a cancelled booking blocks the seat for ever if you keep the row for your records. A **partial index** applies a rule to some rows only:

```sql
CREATE UNIQUE INDEX one_active_booking ON bookings (seat_id)
WHERE cancelled_at IS NULL;
```

Now a seat can have many cancelled bookings and one active one. This works in Postgres and in SQLite.

## What not to put in tables

Store posters, tickets as PDF and videos in blob storage such as Amazon S3, and keep the address in a column. Files make a database large and its backups slow, and blob storage is built to serve them.

## When to choose another kind of database

Start relational. Move one workload to another store when you can name the access pattern that does not fit: full-text search over millions of documents, or a stream of sensor readings written far faster than one machine accepts. "We might need to scale" is not an access pattern, and Postgres covers many special cases itself, including JSON columns and text search.

## Common mistakes

- **Checking only in code.** Two requests can pass the same check before either one writes.
- **Joining to today's price for an old receipt.** Store what was paid.
- **Using floating-point numbers for money.** Use whole kobo or cents, or a decimal type.
- **Allowing `NULL` by default.** Every nullable column is a case that your code must handle. Make columns `NOT NULL` unless "unknown" is a real answer.

## Remember

- List the top questions, then design the tables.
- Store each fact once. A price paid is its own fact.
- Constraints hold for every writer. Checks in code can race.
- Files go in blob storage, and the link goes in the database.
- Use a different database for a specific access pattern, not for fashion.
