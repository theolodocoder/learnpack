import shlex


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
    # TODO 1: return "ask" for anything you can't read
    # TODO 2: cut words(command) into parts at the separators
    # TODO 3: compare the first words of each part with each rule's words
    # TODO 4: the strictest answer wins
    return "allow"
