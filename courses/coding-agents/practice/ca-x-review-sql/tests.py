import sqlite3

from solution import find_user


def check(name, want):
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE customers (id INTEGER, name TEXT)")
    conn.executemany("INSERT INTO customers VALUES (?, ?)", [(1, "Thandi"), (2, "o'neil")])
    try:
        got = find_user(conn, name)
    except sqlite3.Error as error:
        got = f"{type(error).__name__}: {error}"
    finally:
        conn.close()
    assert got == want, f"find_user(conn, {name!r}): expected {want}, got {got}"


def test_finds_an_ordinary_name():
    check("Thandi", (1, "Thandi"))


def test_an_injected_condition_finds_nobody():
    check("x' or '1'='1", None)


def test_finds_a_name_with_an_apostrophe():
    check("o'neil", (2, "o'neil"))


def test_unknown_name_returns_none():
    check("Mateo", None)
