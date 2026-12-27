from solution import find_secrets

# Fake keys, joined from pieces so that scanners don't flag them.
AWS = "AKIA" + "EXAMPLE1" * 2
GITHUB = "ghp_" + "a1B2" * 9
PRIVATE = "-----BEGIN RSA " + "PRIVATE" + " KEY-----"


def make_diff(*lines, path="config.py", start=1):
    head = [f"diff --git a/{path} b/{path}", f"--- a/{path}", f"+++ b/{path}", f"@@ -{start},9 +{start},9 @@"]
    return "\n".join(head + list(lines)) + "\n"


def check(diff, want):
    got = find_secrets(diff)
    # Compare without printing the secret
    assert got == want, f"Expected {want}, got {len(got)} result(s) that don't match"


def test_finds_all_three_patterns():
    diff = make_diff(f"+key = '{AWS}'", f"+token = '{GITHUB}'", f"+{PRIVATE}")
    check(diff, [("config.py", 1), ("config.py", 2), ("config.py", 3)])


def test_ignores_removed_and_unchanged_lines():
    check(make_diff(f"-key = '{AWS}'", f" token = '{GITHUB}'", "+key = os.environ['KEY']"), [])


def test_line_numbers_are_from_the_new_file():
    check(make_diff(" import os", "-old = 1", "-old = 2", " x = 1", f"+key = '{AWS}'", start=40), [("config.py", 42)])


def test_handles_several_files_and_blocks():
    second_block = f"@@ -90,1 +95,2 @@ def load():\n x = 1\n+key = '{GITHUB}'\n"
    diff = make_diff("+x = 1") + second_block + make_diff(f"+k = '{AWS}'", path="src/app.py", start=7)
    check(diff, [("config.py", 96), ("src/app.py", 7)])


def test_near_misses_and_empty_diffs_are_ignored():
    check(make_diff("+name = 'AKIA'", "+prefix = 'ghp_short'"), [])
    check("", [])
