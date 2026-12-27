import sqlite3

from solution import reserve_seat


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
    """A connection where rival user 99 takes seat 1 right after the first SELECT."""

    rival = False

    def execute(self, sql, params=()):
        cur = super().execute(sql, params)
        if self.rival and sql.lstrip().upper().startswith("SELECT"):
            self.rival = False
            rows = cur.fetchall()
            super().execute("UPDATE seats SET held_by = 99 WHERE id = 1 AND held_by IS NULL")
            self.commit()
            return Rows(rows)
        return cur


def make_db():
    db = sqlite3.connect(":memory:", factory=BusyDB)
    db.execute("CREATE TABLE seats (id INTEGER PRIMARY KEY, label TEXT NOT NULL, held_by INTEGER)")
    db.executemany("INSERT INTO seats VALUES (?, ?, NULL)", [(1, "A1"), (2, "A2")])
    db.commit()
    return db


def holder(db, seat_id):
    return db.execute("SELECT held_by FROM seats WHERE id = ?", (seat_id,)).fetchone()[0]


def test_the_first_buyer_gets_the_seat():
    db = make_db()
    assert reserve_seat(db, 1, 7) is True, "Seat 1 was free, so this should return True"
    assert not db.in_transaction, "The transaction is still open. Commit, or use 'with db:'"
    assert holder(db, 1) == 7, f"User 7 should hold seat 1, but held_by is {holder(db, 1)}"
    assert holder(db, 2) is None, "Seat 2 should not have changed"


def test_the_second_buyer_is_refused():
    db = make_db()
    reserve_seat(db, 1, 7)
    assert reserve_seat(db, 1, 8) is False, "Seat 1 is taken, so this should return False"
    assert holder(db, 1) == 7, f"User 7 should still hold seat 1, but held_by is {holder(db, 1)}"
    assert reserve_seat(db, 1, 7) is False, "A second request from the same user should also return False"


def test_an_unknown_seat_is_refused():
    assert reserve_seat(make_db(), 404, 7) is False, "Seat 404 does not exist, so this should return False"


def test_a_rival_between_read_and_write_does_not_cause_a_double_sale():
    db = make_db()
    db.rival = True
    got = reserve_seat(db, 1, 7)
    rival_came = not db.rival   # stays True when the solution never runs a SELECT
    db.rival = False
    want = (False, 99) if rival_came else (True, 7)
    assert (got, holder(db, 1)) == want, (
        f"Expected (result, holder) {want}, got {(got, holder(db, 1))}. "
        "The seat was taken after your SELECT, and your UPDATE did not notice"
    )
