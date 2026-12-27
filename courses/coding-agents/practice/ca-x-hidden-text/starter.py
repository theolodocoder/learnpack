import re

ZERO_WIDTH = "\u200b\u200c\u200d\u2060\ufeff"


def hidden_text(markdown):
    """Return HTML comment contents, then the kinds of zero-width character."""
    found = []
    # TODO: collect comments, including multi-line and unclosed ones
    # TODO: name each kind of zero-width character once
    return found
