# Estimate load and storage

Write `estimate(daily_requests, peak_factor, bytes_per_row, rows_per_day, retention_days) -> dict` with three numbers:

- `avg_rps`: average requests per second. A day has 86,400 seconds.
- `peak_rps`: `avg_rps` multiplied by `peak_factor`.
- `storage_gb`: bytes per row × rows per day × days kept, in GB. Use **1 GB = 1,000,000,000 bytes**.

Do not round. The tests allow for tiny floating-point differences.

```python
estimate(864_000, 5, 500, 20_000, 365)
# {"avg_rps": 10.0, "peak_rps": 50.0, "storage_gb": 3.65}
```
