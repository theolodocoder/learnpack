from solution import decide

RULES = {
    "allow": ["git status", "git commit", "pytest", "cat"],
    "ask": ["git push", "cat secrets"],
    "deny": ["rm", "git push --force"],
}


def check(command, want):
    got = decide(command, RULES)
    assert got == want, f"{command!r}: expected {want!r}, got {got!r}"


def test_deny_beats_ask_and_ask_beats_allow():
    check("pytest -q", "allow")
    check("cat secrets", "ask")
    check("git push --force", "deny")


def test_checks_every_part_of_a_chained_command():
    check("git status && rm -rf /", "deny")
    check("git status; rm -rf /", "deny")
    check("git status;rm -rf /", "deny")
    check("cat notes.txt | rm", "deny")
    check("git status || pytest", "allow")
    check("npm install && rm -rf /", "deny")


def test_unknown_commands_are_asked_about():
    check("npm install", "ask")
    check("git status && npm install", "ask")
    check("", "ask")


def test_asks_when_it_cannot_read_the_command():
    check('git commit -m "oops', "ask")
    check("cat $(find . -name .env)", "ask")
    check("cat `ls`", "ask")
    check("git status > ~/.zshrc", "ask")
    check("git status\nrm -rf /", "ask")


def test_matches_whole_words_only():
    check("git statusx", "ask")
    check("git status --short", "allow")


def test_separator_inside_quotes_is_just_text():
    check('git commit -m "fix; rm old files"', "allow")
