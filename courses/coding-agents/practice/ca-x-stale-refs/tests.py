from solution import stale_refs

FILES = ["src/pricing.py", "src/api/bookings.py", "pyproject.toml"]


def check(text, want):
    got = stale_refs(text, FILES)
    assert got == want, f"For {text!r}: expected {want}, got {got}"


def test_existing_files_and_folders_pass():
    check("`src/pricing.py`, `pyproject.toml`, `src/`, `src/api` and `src/api/`", [])


def test_missing_paths_come_back_once_in_order():
    check("`src/old.py`, `docs/` and again `src/old.py`, then `setup.py`", ["src/old.py", "docs/", "setup.py"])


def test_commands_words_and_links_are_ignored():
    check("Run `pytest -q src/gone.py` or `pytest`. Docs: `https://example.com/a`", [])


def test_half_a_folder_name_is_not_a_folder():
    check("See `src/ap`", ["src/ap"])


def test_text_without_backticks_returns_nothing():
    check("Prices live in src/old.py", [])
