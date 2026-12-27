import sqlite3

from solution import list_events


def make_db(rows):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, title TEXT NOT NULL, created_at INTEGER NOT NULL)")
    db.executemany("INSERT INTO events VALUES (?, ?, ?)", [(i, f"Event {i}", at) for i, at in rows])
    return db


def read_all(db, limit):
    ids, cursor = [], None
    for _ in range(100):
        page, cursor = list_events(db, limit, cursor)
        ids += [row[0] for row in page]
        if cursor is None:
            return ids
    raise AssertionError("Still got a cursor after 100 pages. The last page must return None")


def test_newest_events_come_first():
    page, cursor = list_events(make_db([(1, 100), (2, 300), (3, 200)]), 2)
    want = [(2, "Event 2", 300), (3, "Event 3", 200)]
    assert page == want, f"Expected {want}, got {page}"
    assert isinstance(cursor, str), f"One row is left, so the cursor should be a string, got {cursor!r}"


def test_no_repeats_or_gaps_when_an_event_is_added_between_pages():
    db = make_db([(i, i * 100) for i in range(1, 7)])
    first, cursor = list_events(db, 3)
    db.execute("INSERT INTO events VALUES (99, 'Brand new', 9999)")
    second, _ = list_events(db, 3, cursor)
    got = [row[0] for row in first + second]
    assert got == [6, 5, 4, 3, 2, 1], f"Expected events 6 to 1 once each, got {got}"


def test_events_with_the_same_time_each_appear_once():
    got = read_all(make_db([(i, 500) for i in range(1, 8)]), 2)
    assert got == [7, 6, 5, 4, 3, 2, 1], f"Seven events share one time; expected 7 down to 1, got {got}"


def test_a_full_last_page_has_no_next_cursor():
    page, cursor = list_events(make_db([(1, 100), (2, 200)]), 2)
    assert len(page) == 2, f"Expected both rows, got {page}"
    assert cursor is None, f"Nothing is left after this page, so the cursor should be None, got {cursor!r}"


def test_page_size_is_capped_at_fifty():
    page, cursor = list_events(make_db([(i, i) for i in range(1, 61)]), 1000)
    assert len(page) == 50, f"A limit of 1000 should be cut to 50, got {len(page)} rows"
    assert cursor is not None, "Ten rows are left, so there should be a cursor"


def test_a_malformed_cursor_raises_value_error():
    db = make_db([(1, 100)])
    for bad in ["not-a-cursor", "", "!!!"]:
        try:
            list_events(db, 2, bad)
        except ValueError:
            continue
        raise AssertionError(f"list_events should raise ValueError for the cursor {bad!r}")
