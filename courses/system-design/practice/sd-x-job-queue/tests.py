import sqlite3

from solution import JobQueue


class Setup:
    def __init__(self, jobs=(), lease_s=30, max_attempts=3):
        self.now = 1000
        self.db = sqlite3.connect(":memory:")
        self.db.execute("""CREATE TABLE jobs (
            id INTEGER PRIMARY KEY, payload TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'ready',
            attempts INTEGER NOT NULL DEFAULT 0, worker TEXT, lease_until INTEGER)""")
        self.queue = JobQueue(self.db, lambda: self.now, lease_s, max_attempts)
        for payload in jobs:
            self.queue.enqueue(payload)
        self.db.commit()

    def status(self, job_id):
        row = self.db.execute("SELECT status FROM jobs WHERE id = ?", (job_id,)).fetchone()
        return row and row[0]


def test_two_workers_never_get_the_same_job():
    s = Setup(["a", "b"])
    got = [s.queue.claim("w1"), s.queue.claim("w2"), s.queue.claim("w3")]
    want = [{"id": 1, "payload": "a", "attempts": 1}, {"id": 2, "payload": "b", "attempts": 1}, None]
    assert got == want, f"Expected {want}, got {got}"
    assert not s.db.in_transaction, "claim left its transaction open"


def test_a_completed_job_is_not_handed_out_again():
    s = Setup(["a"])
    s.queue.claim("w1")
    assert s.queue.complete(1, "w2") is False, "w2 does not hold job 1, so it cannot complete it"
    s.now += 29
    assert s.queue.complete(1, "w1") is True, "w1 still holds the lease at 29 seconds"
    s.now += 1000
    assert s.status(1) == "done" and s.queue.claim("w2") is None, "A done job must never be claimed again"


def test_an_expired_lease_goes_to_another_worker():
    s = Setup(["a"])
    s.queue.claim("w1")
    s.now += 29
    assert s.queue.claim("w2") is None, "At 29 seconds w1 still holds the job"
    s.now += 1
    got = s.queue.claim("w2")
    assert got == {"id": 1, "payload": "a", "attempts": 2}, f"At 30 seconds the lease is over, so w2 gets attempt 2. Got {got}"
    assert s.queue.complete(1, "w1") is False, "w1 lost its lease, so its late complete must be refused"
    assert s.queue.fail(1, "w1") is False, "w1 lost its lease, so its late fail must be refused"
    assert s.status(1) == "running", f"Job 1 now belongs to w2 and should be running, got {s.status(1)!r}"


def test_a_worker_whose_lease_expired_cannot_complete_even_if_nobody_took_the_job():
    s = Setup(["a"])
    s.queue.claim("w1")
    s.now += 30
    assert s.queue.complete(1, "w1") is False, "The lease expired at exactly 30 seconds"


def test_a_job_is_dead_after_too_many_attempts():
    s = Setup(["fails", "crashes"], max_attempts=2)
    s.queue.claim("w1")
    assert s.queue.fail(1, "w1") is True and s.status(1) == "ready", "After 1 of 2 attempts the job should be ready again"
    s.queue.claim("w1")
    s.queue.fail(1, "w1")
    assert s.status(1) == "dead", f"After 2 failed attempts job 1 should be dead, got {s.status(1)!r}"
    for _ in range(2):   # job 2: the worker dies and never reports back
        assert s.queue.claim("w1")["id"] == 2, "Job 2 should still be available"
        s.now += 30
    assert s.queue.claim("w1") is None, "Both jobs have used their 2 attempts, so nothing is available"
    assert s.status(2) == "dead", f"Job 2 used its attempts without an answer, so it should be dead, got {s.status(2)!r}"


def test_enqueue_rolls_back_with_the_callers_transaction():
    s = Setup()
    s.queue.enqueue("email booking 1")
    s.db.rollback()
    assert s.queue.claim("w1") is None, "The caller rolled back, so the job must be gone. enqueue should not commit"
