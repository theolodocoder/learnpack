import sqlite3


class JobQueue:
    """A job queue in a database table, with leases and a limit on attempts."""

    def __init__(self, db, clock, lease_s, max_attempts):
        self.db = db
        self.clock = clock
        self.lease_s = lease_s
        self.max_attempts = max_attempts

    def enqueue(self, payload) -> int:
        """Add a ready job. Does not commit."""
        # TODO
        return 0

    def claim(self, worker):
        """Lease the next available job to this worker, or return None."""
        # TODO: bury jobs that ran out of attempts, then take one job
        return None

    def complete(self, job_id, worker) -> bool:
        """Mark the job done if this worker still holds it."""
        # TODO
        return None

    def fail(self, job_id, worker) -> bool:
        """Give the job back, or bury it after too many attempts."""
        # TODO
        return None


db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE jobs (
    id INTEGER PRIMARY KEY, payload TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'ready',
    attempts INTEGER NOT NULL DEFAULT 0, worker TEXT, lease_until INTEGER)""")
queue = JobQueue(db, clock=lambda: 0, lease_s=30, max_attempts=3)
queue.enqueue("email booking 1")
db.commit()
print(queue.claim("w1"))   # want {'id': 1, 'payload': 'email booking 1', 'attempts': 1}
