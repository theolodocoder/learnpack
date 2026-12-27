# Score a shard key

Before splitting `bookings` across database servers, test a candidate key on real data. Write `score_key(rows, queries, key, shards) -> dict`.

- `rows`: a list of dicts, such as `{"organiser_id": 3, "event_id": 40, "day": "2026-12-27"}`.
- `queries`: a list of dicts with a `name` and `filters`, the list of columns the query compares with `=`. For example `{"name": "event bookings", "filters": ["event_id"]}`.
- `key`: the column to split by.
- `shards`: the number of shards.

Return two values:

- `largest_share`: the share of all rows, from 0 to 1, that land on the fullest shard. With no rows, `0.0`.
- `single_shard_queries`: the names of the queries that can go to one shard, in input order. A query can when `key` is in its `filters`. Any other query must ask every shard.

The shard of a value is `shard_of(value, shards)`, which is in the starter. Use it as it is, because the tests expect the same placement. Python's own `hash()` changes between runs for text, so real systems use a fixed hash like this one.

```python
rows = [{"organiser_id": 1, "day": "mon"}, {"organiser_id": 2, "day": "mon"}]
queries = [{"name": "my events", "filters": ["organiser_id"]}, {"name": "daily report", "filters": ["day"]}]
score_key(rows, queries, "day", 4)
# {"largest_share": 1.0, "single_shard_queries": ["daily report"]}
```
