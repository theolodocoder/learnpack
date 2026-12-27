import sqlite3

from solution import KeyConflict, create_booking

DAY = 86_400


def make_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE bookings (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, seat_id INTEGER NOT NULL UNIQUE)")
    db.execute("""CREATE TABLE idempotency_keys (
        key TEXT PRIMARY KEY, request TEXT NOT NULL, response TEXT NOT NULL, created_at INTEGER NOT NULL)""")
    return db


def count(db, table):
    return db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]


def assert_integrity_error(db, key, request):
    try:
        create_booking(db, key, request, 0)
    except sqlite3.IntegrityError:
        return
    raise AssertionError("The sqlite3.IntegrityError should reach the caller")


def test_a_repeat_returns_the_same_response_and_books_once():
    db = make_db()
    first = create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, 0)
    assert first == {"booking_id": 1, "user_id": 7, "seat_id": 1}, f"Unexpected first response: {first}"
    assert not db.in_transaction, "The transaction is still open. Commit, or use 'with db:'"
    again = create_booking(db, "k1", {"seat_id": 1, "user_id": 7}, DAY - 1)
    assert again == first, f"A repeat should return {first}, got {again}"
    assert count(db, "bookings") == 1, f"Expected 1 booking, found {count(db, 'bookings')}"


def test_different_keys_make_different_bookings():
    db = make_db()
    a = create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, 0)
    b = create_booking(db, "k2", {"user_id": 7, "seat_id": 2}, 0)
    assert a["booking_id"] != b["booking_id"], "Two keys should give two bookings"
    assert count(db, "bookings") == 2, f"Expected 2 bookings, found {count(db, 'bookings')}"


def test_the_same_key_with_a_different_request_is_a_conflict():
    db = make_db()
    create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, 0)
    try:
        create_booking(db, "k1", {"user_id": 7, "seat_id": 2}, 10)
    except KeyConflict:
        assert count(db, "bookings") == 1, "A conflict must not create a booking"
        return
    raise AssertionError("Key k1 was used for seat 1, so using it for seat 2 should raise KeyConflict")


def test_a_failed_booking_does_not_keep_its_key():
    db = make_db()
    create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, 0)
    assert_integrity_error(db, "k2", {"user_id": 8, "seat_id": 1})   # the seat is taken
    assert count(db, "idempotency_keys") == 1, "The booking failed, so key k2 must not be stored"
    assert not db.in_transaction, "The failed transaction is still open. Roll it back, or use 'with db:'"


def test_a_failed_key_does_not_keep_its_booking():
    db = make_db()
    db.execute("""CREATE TRIGGER key_fails BEFORE INSERT ON idempotency_keys
                  BEGIN SELECT RAISE(ABORT, 'disk full'); END""")
    assert_integrity_error(db, "k1", {"user_id": 7, "seat_id": 1})
    assert count(db, "bookings") == 0, "The key was not saved, so the booking must be rolled back too"


def test_an_expired_key_counts_as_new():
    db = make_db()
    create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, 0)
    second = create_booking(db, "k1", {"user_id": 7, "seat_id": 2}, DAY)
    assert second["seat_id"] == 2 and count(db, "bookings") == 2, "At exactly 24 hours the key has expired, so this is a new booking"
    again = create_booking(db, "k1", {"user_id": 7, "seat_id": 2}, DAY + 5)
    assert again == second, f"The stored row should now hold the new response {second}, got {again}"
