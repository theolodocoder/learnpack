# Add the one index this query needs

The "My bookings" page runs this query for every visit:

```sql
SELECT id, event_id, created_at FROM bookings
WHERE user_id = ? ORDER BY created_at DESC LIMIT 20
```

The table has no index yet:

```sql
CREATE TABLE bookings (
    id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, event_id INTEGER NOT NULL,
    created_at TEXT NOT NULL          -- 'YYYY-MM-DD HH:MM:SS'
)
```

Write `add_index(db)`, which creates **exactly one** index so that:

- the query plan uses `SEARCH` with your index, instead of scanning the table;
- the plan has no `TEMP B-TREE` step, which means no separate sort;
- the query still returns the same rows, and the data is unchanged.

Name the index whatever you like. The starter prints the plan so you can see it change. The last column of each plan row is the readable part.
