**Goal:** the part of Seatly that must never be wrong: tables that refuse bad data, fast queries, and a booking function that never sells a seat twice.

Use Python with the built-in `sqlite3` module, so there is nothing to install. If you know Postgres and have it running, use that instead. Your repository from the first project is a good home for it.

## What to build

- `schema.sql` with `events`, `seats` and `bookings`, plus a `users` table if you like.
- `seed.py` that fills a database file with test data: 200 events, 100 seats each, and 15,000 bookings spread over 1,000 users.
- `booking.py` with `book_seat(db, seat_id, user_id)`, which returns the booking or a clear "seat taken".
- Two indexes, each with its reason and its plan before and after, in `INDEXES.md`.
- Tests.

## Rules

- Every column is `NOT NULL` unless you can say what an empty value means.
- One active booking per seat, enforced by the database. A cancelled booking stays in the table and frees the seat.
- The booking stores the price that was paid, in whole kobo or cents.
- `book_seat` decides by a conditional write or a constraint, never by a `SELECT` alone.

## Plan

1. Write your top five queries in a file before you write any table.
2. Write the schema. For each rule, try to break it by hand and check that the database refuses.
3. Write `seed.py`. Use `random.Random(1)` so that every run gives the same data.
4. Run each of the five queries with `EXPLAIN QUERY PLAN`. Look for `SCAN` on a large table and for `TEMP B-TREE`.
5. Add the two indexes that help most. Save the plan before and after.
6. Write `book_seat`, then the tests below.

## Check yourself

Tests you should have:

- Booking a free seat works. Booking it again is refused, and the first booking is unchanged.
- Cancelling and then booking the same seat again works.
- A booking for a seat that does not exist is refused.
- **The overlap test.** Open the database file with two connections. Read the seat as free on both, then book on both. Exactly one may succeed.
- After 1,000 random attempts by different users on 50 seats, no seat has more than one active booking. This query must return no rows (change `cancelled_at` if yours is named differently):

```sql
SELECT seat_id, COUNT(*) FROM bookings
WHERE cancelled_at IS NULL
GROUP BY seat_id HAVING COUNT(*) > 1;
```

With two connections, use short transactions and `with db:`. SQLite lets one connection write at a time, and a second one waits a few seconds before it raises `database is locked`.

## Stretch goals

- Add seat holds that expire after 10 minutes. Pass the current time in as an argument so that you can test it.
- Load the same data into Postgres, run `EXPLAIN ANALYZE` on the same queries, and note what differs.
- Time 5,000 inserts with two indexes and then with eight.
