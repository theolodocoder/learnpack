# Choose an index by reading the query plan

Seatly's "My bookings" page took 5 ms in testing. With two million bookings it takes several seconds, and someone suggests a bigger server. The page reads every booking in the table to find twenty of them. One index fixes it, and the database will tell you which one if you ask.

An **index** is a sorted copy of some columns with pointers to the rows, like the index at the back of a book. Without one, the database reads the whole table.

## Ask for the plan first

The **query plan** says how the database will run a query. Put `EXPLAIN QUERY PLAN` in front in SQLite, or `EXPLAIN` in Postgres.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE bookings (
    id INTEGER PRIMARY KEY, user_id INTEGER, event_id INTEGER, created_at TEXT)""")

QUERY = "SELECT id, event_id FROM bookings WHERE user_id = 7 ORDER BY created_at DESC LIMIT 20"

def plan(query):
    return [row[3] for row in db.execute("EXPLAIN QUERY PLAN " + query)]

print(plan(QUERY))   # ['SCAN bookings', 'USE TEMP B-TREE FOR ORDER BY']
```

Two words matter:

- **SCAN**: read every row. On a big table this is usually the problem.
- **SEARCH**: jump to the right place using an index.

`USE TEMP B-TREE` means that the rows are sorted in a separate step after they are found.

> **Note:** Postgres uses other words: `Seq Scan` for a full scan, `Index Scan` or `Bitmap Heap Scan` for index use, and `Sort` for the sorting step. `EXPLAIN ANALYZE` also runs the query and shows real times. On a small table Postgres may choose a full scan even when an index exists, because that is faster, so test with a realistic amount of data.

## Equality first, then range or sort

An index on several columns is sorted by the first column, then by the second within the first. Think of a phone book sorted by surname, then first name.

```python
db.execute("CREATE INDEX by_user ON bookings (user_id)")
print(plan(QUERY))
# ['SEARCH bookings USING INDEX by_user (user_id=?)', 'USE TEMP B-TREE FOR ORDER BY']

db.execute("DROP INDEX by_user")
db.execute("CREATE INDEX by_user_time ON bookings (user_id, created_at)")
print(plan(QUERY))
# ['SEARCH bookings USING INDEX by_user_time (user_id=?)']
```

The first index finds the user's rows but still sorts them. The second holds each user's bookings already in time order, so the database walks to the newest and reads twenty.

The rule for most queries: put columns compared with `=` first, then the one column used for a range (`<`, `>`) or for `ORDER BY`.

Reversing the order gives a much worse index for this query. `(created_at, user_id)` is a phone book sorted by first name: finding every Okafor means reading all of it.

One index can serve several queries, as long as they use its **leading** columns. `(user_id, created_at)` also helps `WHERE user_id = 7` alone. It usually does not help `WHERE created_at > ...` alone. This is a strong default and not a law: recent Postgres versions can sometimes skip over a missing leading column.

## Do not wrap the column

An index on `created_at` is sorted by `created_at`. It is not sorted by `date(created_at)`.

```python
db.execute("CREATE INDEX by_time ON bookings (created_at)")

print(plan("SELECT id FROM bookings WHERE date(created_at) = '2026-12-27'"))
# ['SCAN bookings USING COVERING INDEX by_time']
print(plan("SELECT id FROM bookings "
           "WHERE created_at >= '2026-12-27' AND created_at < '2026-12-28'"))
# ['SEARCH bookings USING COVERING INDEX by_time (created_at>? AND created_at<?)']
```

The first query uses the index as a smaller copy of the table and still reads all of it. The word is still SCAN. (A **covering** index holds every column the query needs, so the table itself is not read.)

The same thing happens with `lower(email) = ...` and `price_kobo / 100 = 50`. Move the work to the other side of the comparison. When you cannot, both databases let you index the expression itself, for example `CREATE INDEX ON users (lower(email))` in Postgres.

## Every index has a price

Each insert must also update every index on the table, and so must an update to an indexed column or a delete. Indexes also use disk and memory. The Postgres manual advises removing the ones you do not use.

So add an index for a query you have seen to be slow, and check now and then that each one is used. Postgres counts this in the `pg_stat_user_indexes` view, where `idx_scan` is the number of times an index was used. Before you drop one with a count of 0, check the replicas as well (copies of the database that serve reads), and check that it does not enforce a `UNIQUE` rule.

On a busy Postgres table, create indexes with `CREATE INDEX CONCURRENTLY`. A plain `CREATE INDEX` blocks writes until it finishes.

> **Try it:** Run the code above, then change the query to `WHERE event_id = 3 ORDER BY created_at DESC`. Predict the plan before you print it, then write the index that fixes it.

## Common mistakes

- **Adding an index for each column.** Two separate indexes rarely equal one index on both columns.
- **Guessing.** Read the plan before and after. If it did not change, drop the index.
- **Testing on ten rows.** Every query is fast on ten rows, and the planner may not use the index at all.
- **Forgetting writes.** Nine indexes on a busy table make every booking slower.

## Remember

- Read the plan first: SCAN reads everything, SEARCH uses the index to jump.
- Equality columns first, then the range or sort column.
- The right composite index also removes the sort.
- Compare the bare column, not a function of it.
- Every index slows writes, so remove the unused ones.
