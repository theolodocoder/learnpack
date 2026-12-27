import sqlite3

from solution import rewrite_query

SLOW = """SELECT id, user_id, created_at FROM bookings
WHERE date(created_at) = :day ORDER BY created_at, id"""


def make_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE bookings (id INTEGER PRIMARY KEY, user_id INTEGER, created_at TEXT NOT NULL)")
    db.execute("CREATE INDEX bookings_created ON bookings (created_at)")
    db.executemany("INSERT INTO bookings VALUES (?, ?, ?)", [
        (1, 7, "2026-12-26 23:59:59"), (2, 8, "2026-12-27 18:30:00"), (3, 9, "2026-12-27 00:00:00"),
        (4, 7, "2026-12-27 23:59:59"), (5, 8, "2026-12-28 00:00:00"), (6, 9, "2026-12-31 10:00:00"),
        (7, 7, "2027-01-01 00:00:00"), (8, 8, "2026-12-27 18:30:00"),
    ])
    return db


def run(day):
    return make_db().execute(rewrite_query(), {"day": day}).fetchall()


def test_returns_the_same_rows_as_the_slow_query():
    want = make_db().execute(SLOW, {"day": "2026-12-27"}).fetchall()
    got = run("2026-12-27")
    assert got == want, f"Expected {want}, got {got}"


def test_midnight_belongs_to_the_day_that_starts():
    ids = [row[0] for row in run("2026-12-27")]
    assert 3 in ids, "The booking at 00:00:00 on 27 December is missing"
    assert 5 not in ids, "The booking at 00:00:00 on 28 December belongs to the next day"


def test_works_on_the_last_day_of_the_year():
    got = [row[0] for row in run("2026-12-31")]
    assert got == [6], f"Only booking 6 is on 31 December, got {got}"


def test_the_plan_searches_the_index():
    rows = make_db().execute("EXPLAIN QUERY PLAN " + rewrite_query(), {"day": "2026-12-27"})
    plan = " | ".join(row[3] for row in rows)
    assert "SEARCH" in plan and "bookings_created" in plan, f"The plan should SEARCH using bookings_created. Plan: {plan}"
