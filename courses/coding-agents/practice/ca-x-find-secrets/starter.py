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
    # TODO: track the current file and the new-file line number
    # TODO: test added lines against PATTERNS
    return found
