import sqlite3

from solution import add_index

QUERY = """SELECT id, event_id, created_at FROM bookings
WHERE user_id = ? ORDER BY created_at DESC LIMIT 20"""


def make_db():
    db = sqlite3.connect(":memory:")
    db.execute("""CREATE TABLE bookings (
        id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, event_id INTEGER NOT NULL, created_at TEXT NOT NULL)""")
    db.executemany(
        "INSERT INTO bookings VALUES (?, ?, ?, ?)",
        [(i, i % 10, i % 37, f"2026-11-{i % 28 + 1:02} {i // 60:02}:{i % 60:02}:00") for i in range(1, 1001)],
    )
    db.commit()
    return db


def indexes(db):
    return [row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type = 'index'")]


def plan(db):
    return " | ".join(row[3] for row in db.execute("EXPLAIN QUERY PLAN " + QUERY, (7,)))


def test_adds_exactly_one_index():
    db = make_db()
    add_index(db)
    got = indexes(db)
    assert len(got) == 1, f"Expected one new index, found {got}"


def test_the_query_searches_your_index():
    db = make_db()
    add_index(db)
    names, text = indexes(db), plan(db)
    assert names, "No index was created"
    assert "SEARCH" in text and names[0] in text, f"The plan should SEARCH using your index. Plan: {text}"


def test_the_query_no_longer_sorts():
    db = make_db()
    add_index(db)
    text = plan(db)
    assert "TEMP B-TREE" not in text, f"The rows are still sorted in a separate step. Plan: {text}"


def test_the_results_are_unchanged():
    db = make_db()
    before = db.execute(QUERY, (7,)).fetchall()
    add_index(db)
    after = db.execute(QUERY, (7,)).fetchall()
    assert after == before and len(after) == 20, "The query must return the same 20 rows as before"
