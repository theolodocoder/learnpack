from solution import find_secrets

# Fake values, built from pieces so secret scanners leave this file alone.
AWS = "AKIA" + "IOSFODNN7EXAMPLE"
GITHUB = "ghp" + "_" + "aB3" * 12
PRIVATE = "-----BEGIN " + "RSA PRIVATE" + " KEY-----"


def check(files, want):
    got = find_secrets(files)
    assert got == want, f"want {want}, got {got}"


def test_finds_each_kind_of_secret():
    check({"a.py": f"key = '{AWS}'"}, [("a.py", 1, "aws key", "AKIA...")])
    check({"b.env": f"TOKEN={GITHUB}"}, [("b.env", 1, "github token", "ghp_...")])
    check({"c.pem": PRIVATE}, [("c.pem", 1, "private key", "----...")])
    check({"d.pem": "-----BEGIN " + "PRIVATE" + " KEY-----"}, [("d.pem", 1, "private key", "----...")])


def test_reports_file_and_line_in_order():
    files = {"z.py": f"import os\n\ntoken = '{GITHUB}'\nkey = '{AWS}'\n", "a.py": f"x = '{AWS}'"}
    check(files, [("z.py", 3, "github token", "ghp_..."), ("z.py", 4, "aws key", "AKIA..."), ("a.py", 1, "aws key", "AKIA...")])


def test_never_returns_the_whole_secret():
    got = find_secrets({"a.py": f"key = '{AWS}'"})
    assert got, "the key should be found"
    assert AWS not in repr(got), "mask the secret: first four characters, then ..."


def test_ignores_code_that_reads_from_the_environment():
    check({"a.py": "key = os.environ['AWS_KEY']\ntoken = os.environ['GITHUB_TOKEN']"}, [])


def test_ignores_text_that_only_looks_similar():
    check({"a.md": "AKIA is a prefix\nghp_short\n" + AWS + "EXTRA\n-----BEGIN CERTIFICATE-----"}, [])
