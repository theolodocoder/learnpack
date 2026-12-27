import sqlite3

from solution import create_schema

EVENT = "INSERT INTO events (id, title, price_kobo) VALUES (?, ?, ?)"
SEAT = "INSERT INTO seats (id, event_id, label) VALUES (?, ?, ?)"
BOOKING = "INSERT INTO bookings (id, seat_id, user_id, price_paid_kobo) VALUES (?, ?, ?, ?)"


def make_db():
    """Two events; event 1 has seats 1 (A1) and 2 (A2)."""
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    create_schema(db)
    db.execute(EVENT, (1, "Jazz night", 500_000))
    db.execute(EVENT, (2, "Free talk", 0))
    db.execute(SEAT, (1, 1, "A1"))
    db.execute(SEAT, (2, 1, "A2"))
    return db


def assert_rejected(db, sql, params, why):
    try:
        db.execute(sql, params)
    except sqlite3.IntegrityError:
        return
    raise AssertionError(why)


def test_valid_rows_are_accepted():
    db = make_db()
    db.execute(SEAT, (3, 2, "A1"))   # same label, different event
    db.execute(BOOKING, (1, 1, 7, 500_000))
    db.execute(BOOKING, (2, 3, 7, 0))   # same user, free event
    count = db.execute("SELECT COUNT(*) FROM bookings").fetchone()[0]
    assert count == 2, f"Two valid bookings should be stored, found {count}"


def test_a_seat_cannot_be_booked_twice():
    db = make_db()
    db.execute(BOOKING, (1, 1, 7, 500_000))
    assert_rejected(db, BOOKING, (2, 1, 8, 500_000), "Seat 1 was booked twice. Which column must be unique?")


def test_a_booking_needs_a_real_seat_and_a_seat_needs_a_real_event():
    db = make_db()
    assert_rejected(db, BOOKING, (1, 999, 7, 500_000), "A booking for seat 999 was accepted, but there is no such seat")
    assert_rejected(db, SEAT, (9, 999, "A1"), "A seat for event 999 was accepted, but there is no such event")


def test_negative_prices_are_rejected():
    db = make_db()
    assert_rejected(db, EVENT, (3, "Oops", -1), "An event with a negative price was accepted")
    assert_rejected(db, BOOKING, (1, 1, 7, -1), "A booking with a negative price was accepted")


def test_one_event_cannot_repeat_a_seat_label():
    assert_rejected(make_db(), SEAT, (9, 1, "A1"), "Event 1 now has two seats called A1")


def test_every_column_is_required():
    db = make_db()
    for sql, params, column in [
        (EVENT, (3, None, 100), "events.title"),
        (EVENT, (3, "Talk", None), "events.price_kobo"),
        (SEAT, (9, None, "B1"), "seats.event_id"),
        (SEAT, (9, 1, None), "seats.label"),
        (BOOKING, (1, None, 7, 100), "bookings.seat_id"),
        (BOOKING, (1, 1, None, 100), "bookings.user_id"),
        (BOOKING, (1, 1, 7, None), "bookings.price_paid_kobo"),
    ]:
        assert_rejected(db, sql, params, f"{column} accepted NULL")
