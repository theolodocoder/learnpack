class JobQueue:
    """A job queue in a database table, with leases and a limit on attempts."""

    def __init__(self, db, clock, lease_s, max_attempts):
        self.db = db
        self.clock = clock
        self.lease_s = lease_s
        self.max_attempts = max_attempts

    def enqueue(self, payload) -> int:
        """Add a ready job. Does not commit."""
        return self.db.execute("INSERT INTO jobs (payload) VALUES (?)", (payload,)).lastrowid

    def claim(self, worker):
        """Lease the next available job to this worker, or return None."""
        now = self.clock()
        with self.db:
            self.db.execute(
                "UPDATE jobs SET status = 'dead' WHERE status = 'running' AND lease_until <= ? AND attempts >= ?",
                (now, self.max_attempts),
            )
            # One statement finds the job and takes it, so two workers cannot get the same one.
            row = self.db.execute(
                """UPDATE jobs SET status = 'running', attempts = attempts + 1, worker = ?, lease_until = ?
                   WHERE id = (SELECT id FROM jobs
                               WHERE status = 'ready' OR (status = 'running' AND lease_until <= ?)
                               ORDER BY id LIMIT 1)
                   RETURNING id, payload, attempts""",
                (worker, now + self.lease_s, now),
            ).fetchone()
        return {"id": row[0], "payload": row[1], "attempts": row[2]} if row else None

    def complete(self, job_id, worker) -> bool:
        """Mark the job done if this worker still holds it."""
        return self._finish(job_id, worker, "'done'", ())

    def fail(self, job_id, worker) -> bool:
        """Give the job back, or bury it after too many attempts."""
        return self._finish(
            job_id, worker, "CASE WHEN attempts >= ? THEN 'dead' ELSE 'ready' END", (self.max_attempts,)
        )

    def _finish(self, job_id, worker, new_status, params) -> bool:
        with self.db:
            cur = self.db.execute(
                f"""UPDATE jobs SET status = {new_status}
                    WHERE id = ? AND worker = ? AND status = 'running' AND lease_until > ?""",
                (*params, job_id, worker, self.clock()),
            )
        return cur.rowcount == 1
