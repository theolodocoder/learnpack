import sqlite3

from solution import find_user

SEEN = []  # every SQL text the learner's code runs


class SpyCursor(sqlite3.Cursor):
    def execute(self, sql, params=()):
        SEEN.append(sql)
        return super().execute(sql, params)


class SpyConnection(sqlite3.Connection):
    def cursor(self, factory=SpyCursor):
        return super().cursor(factory)

    def execute(self, sql, params=()):
        return self.cursor().execute(sql, params)


def shop():
    conn = sqlite3.connect(":memory:", factory=SpyConnection)
    conn.execute("CREATE TABLE users (id INTEGER, name TEXT, email TEXT)")
    for row in [(1, "Amina", "a@x.example"), (2, "Tunde", "t@x.example"), (3, "O'Brien", "o@x.example"), (4, "Amina", "a2@x.example")]:
        conn.execute("INSERT INTO users VALUES (?, ?, ?)", row)
    SEEN.clear()
    return conn


def search(name):
    try:
        return find_user(shop(), name)
    except sqlite3.Error as e:
        raise AssertionError(f"searching for {name!r} broke the query: {e}")


def test_finds_users_by_exact_name():
    got = search("Amina")
    assert got == [(1, "Amina"), (4, "Amina")], f"two users are called Amina, got {got}"
    assert search("Nobody") == [], "an unknown name should return an empty list"


def test_a_name_with_a_quote_works():
    got = search("O'Brien")
    assert got == [(3, "O'Brien")], f"O'Brien is a real name and should be found, got {got}"


def test_injection_text_matches_nobody():
    for attack in ("' OR 1=1 --", "' UNION SELECT id, email FROM users --"):
        got = search(attack)
        assert got == [], f"{attack!r} is only a strange name, so want [], got {got}"


def test_the_name_never_appears_in_the_sql():
    search("Tunde")
    assert SEEN, "run the query on the connection you were given"
    assert not any("Tunde" in sql for sql in SEEN), "send the name as a parameter, not inside the SQL text"
