import re

ZERO_WIDTH = "\u200b\u200c\u200d\u2060\ufeff"


def hidden_text(markdown):
    """Return HTML comment contents, then the kinds of zero-width character."""
    comments = re.findall(r"<!--(.*?)(?:-->|\Z)", markdown, flags=re.DOTALL)
    found = [comment.strip() for comment in comments if comment.strip()]
    kinds = dict.fromkeys(char for char in markdown if char in ZERO_WIDTH)
    return found + [f"zero-width U+{ord(char):04X}" for char in kinds]
