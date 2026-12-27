import sqlite3

from solution import save_with_version


class Rows:
    """Rows that were already read, with the cursor methods a solution might call."""

    def __init__(self, rows):
        self.rows = iter(rows)

    def fetchone(self):
        return next(self.rows, None)

    def fetchall(self):
        return list(self.rows)

    def __iter__(self):
        return self.rows


class BusyDB(sqlite3.Connection):
    """A connection where another organiser saves event 1 right after the first SELECT."""

    rival = False

    def execute(self, sql, params=()):
        cur = super().execute(sql, params)
        if self.rival and sql.lstrip().upper().startswith("SELECT"):
            self.rival = False
            rows = cur.fetchall()
            super().execute("UPDATE event_pages SET description = 'Rival text', version = version + 1 WHERE event_id = 1")
            self.commit()
            return Rows(rows)
        return cur


def make_db():
    db = sqlite3.connect(":memory:", factory=BusyDB)
    db.execute("CREATE TABLE event_pages (event_id INTEGER PRIMARY KEY, description TEXT NOT NULL, version INTEGER NOT NULL)")
    db.executemany("INSERT INTO event_pages VALUES (?, ?, ?)", [(1, "Doors at 6", 3), (2, "Free entry", 3)])
    db.commit()
    return db


def page(db, event_id):
    return db.execute("SELECT description, version FROM event_pages WHERE event_id = ?", (event_id,)).fetchone()


def test_a_save_with_the_current_version_works():
    db = make_db()
    assert save_with_version(db, 1, "Doors at 7", 3) is True, "Version 3 is current, so this should return True"
    assert not db.in_transaction, "The transaction is still open. Commit, or use 'with db:'"
    assert page(db, 1) == ("Doors at 7", 4), f"Expected ('Doors at 7', 4), got {page(db, 1)}"
    assert page(db, 2) == ("Free entry", 3), "Event 2 should not have changed"


def test_a_stale_save_is_refused_and_changes_nothing():
    db = make_db()
    save_with_version(db, 1, "Doors at 7", 3)
    assert save_with_version(db, 1, "Doors at 8", 3) is False, "The page is at version 4 now, so saving from version 3 must fail"
    assert page(db, 1) == ("Doors at 7", 4), f"The first save should still be there, got {page(db, 1)}"


def test_an_unknown_event_is_refused():
    assert save_with_version(make_db(), 404, "Hello", 1) is False, "Event 404 does not exist, so this should return False"


def test_a_save_between_your_read_and_write_is_not_erased():
    db = make_db()
    db.rival = True
    got = save_with_version(db, 1, "Doors at 7", 3)
    rival_came = not db.rival   # stays True when the solution never runs a SELECT
    db.rival = False
    want = (False, ("Rival text", 4)) if rival_came else (True, ("Doors at 7", 4))
    assert (got, page(db, 1)) == want, f"Expected {want}, got {(got, page(db, 1))}. The other organiser's save was lost"
