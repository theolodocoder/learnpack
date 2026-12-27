import re

# Pieces are joined so that secret scanners don't flag this file.
PATTERNS = [
    "AKIA" + "[A-Z0-9]{16}",
    "ghp_" + "[A-Za-z0-9]{36}",
    "-----BEGIN " + "[A-Z ]*" + "PRIVATE" + " KEY-----",
]


def find_secrets(diff):
    """Return (file, line) for each added line that looks like a secret."""
    found = []
    path, line = None, 0
    for text in diff.splitlines():
        if text.startswith("+++ "):
            path = text[4:].removeprefix("b/")
        elif text.startswith("@@"):
            line = int(re.search(r"\+(\d+)", text).group(1))
        elif text.startswith("+"):
            if any(re.search(pattern, text) for pattern in PATTERNS):
                found.append((path, line))
            line += 1
        elif text.startswith(" "):
            line += 1
    return found
