import sqlite3

from solution import list_products


def shop():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE products (name TEXT, price INTEGER)")
    conn.executemany("INSERT INTO products VALUES (?, ?)", [("Yam", 700), ("Rice", 1500), ("Garri", 700), ("Beans", 900)])
    return conn


def rejects(conn, sort):
    try:
        got = list_products(conn, sort)
    except ValueError:
        return
    except Exception as e:
        raise AssertionError(f"sort={sort!r} should raise ValueError, but it raised {type(e).__name__}")
    raise AssertionError(f"sort={sort!r} should raise ValueError, got {got}")


def test_sorts_by_name():
    got = [name for name, _ in list_products(shop(), "name")]
    assert got == ["Beans", "Garri", "Rice", "Yam"], f"want names A to Z, got {got}"


def test_sorts_by_price_then_name():
    got = list_products(shop(), "price")
    want = [("Garri", 700), ("Yam", 700), ("Beans", 900), ("Rice", 1500)]
    assert got == want, f"want {want}, got {got}"


def test_any_other_value_raises_value_error():
    for sort in ("rating", "", "NAME", "price DESC", "(SELECT 1)"):
        rejects(shop(), sort)


def test_the_table_survives_an_attack():
    conn = shop()
    rejects(conn, "price; DROP TABLE products")
    count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    assert count == 4, f"all 4 products should still be there, got {count}"
