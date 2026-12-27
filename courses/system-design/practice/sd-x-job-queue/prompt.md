# Build a job queue on a table

Write `JobQueue(db, clock, lease_s, max_attempts)`, a queue stored in the app's own database.

```sql
CREATE TABLE jobs (
    id INTEGER PRIMARY KEY, payload TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'ready',      -- ready, running, done or dead
    attempts INTEGER NOT NULL DEFAULT 0, worker TEXT, lease_until INTEGER)
```

The table already exists. `clock()` returns seconds. A **lease** is a worker's claim on a job for `lease_s` seconds.

- `enqueue(payload) -> int`: adds a ready job and returns its id. It must **not** commit, so the job is saved or rolled back together with the caller's own changes.
- `claim(worker) -> dict | None`: takes the available job with the lowest id and commits.
  - Available means `ready`, or `running` with an expired lease. A lease has expired when `clock() >= lease_until`.
  - Before choosing, change every job with an expired lease and `attempts >= max_attempts` to `dead`. Its worker has died too often.
  - Set the job to `running`, add 1 to `attempts`, store the worker, and set `lease_until` to `clock() + lease_s`.
  - Return `{"id": ..., "payload": ..., "attempts": ...}` with the new number of attempts, or `None` if nothing is available.
- `complete(job_id, worker) -> bool`: sets the job to `done` and commits, but only if this worker holds an unexpired lease on it. Otherwise changes nothing and returns `False`.
- `fail(job_id, worker) -> bool`: the same check. Then the job becomes `dead` if `attempts >= max_attempts`, otherwise `ready` again. Commits and returns `True`.

`claim`, `complete` and `fail` must leave no open transaction.

> **Note:** If you use `UPDATE ... RETURNING`, fetch the row before the commit.
