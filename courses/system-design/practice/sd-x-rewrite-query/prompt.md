# Rewrite a query so it can use its index

The daily sales report is slow, even though `bookings` has an index on `created_at`:

```sql
CREATE INDEX bookings_created ON bookings (created_at);   -- text, 'YYYY-MM-DD HH:MM:SS'

SELECT id, user_id, created_at FROM bookings
WHERE date(created_at) = :day
ORDER BY created_at, id
```

`date(...)` is applied to every row, so the database cannot jump to one day in the index.

Write `rewrite_query() -> str`, which returns a new `SELECT` that:

- takes the same single named parameter `:day`, for example `"2026-12-27"`;
- returns the same columns and the same rows in the same order, including bookings at exactly `00:00:00`, and **not** including midnight of the next day;
- uses `SEARCH` with the index `bookings_created` in its plan.

Useful facts: text in this format compares in time order, `'2026-12-27' <= '2026-12-27 00:00:00'` is true, and in SQLite `date(:day, '+1 day')` gives the next day.
