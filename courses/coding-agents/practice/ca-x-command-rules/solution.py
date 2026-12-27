import shlex

UNREADABLE = ("$(", "`", "<", ">", "\n")


def words(command):
    """Split like a shell does. Separators such as && and ; come out as their own words.

    Raises ValueError when a quote is never closed.
    """
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";|&")
    lexer.whitespace_split = True
    lexer.commenters = ""
    return list(lexer)


def decide(command, rules):
    """Return "allow", "ask" or "deny" for a shell command."""
    if any(mark in command for mark in UNREADABLE):
        return "ask"
    try:
        tokens = words(command)
    except ValueError:
        return "ask"

    parts = [[]]
    for token in tokens:
        if set(token) <= set(";|&"):
            parts.append([])
        else:
            parts[-1].append(token)
    parts = [part for part in parts if part]

    def matches(part, level):
        return any(part[: len(rule.split())] == rule.split() for rule in rules[level])

    if any(matches(part, "deny") for part in parts):
        return "deny"
    if parts and all(matches(p, "allow") and not matches(p, "ask") for p in parts):
        return "allow"
    return "ask"
