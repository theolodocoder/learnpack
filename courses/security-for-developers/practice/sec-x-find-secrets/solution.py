import re

PATTERNS = {
    "aws key": r"\bAKIA[A-Z0-9]{16}\b",
    "github token": r"\bghp_[A-Za-z0-9]{36}\b",
    "private key": r"-----BEGIN[A-Z ]*PRIVATE KEY-----",
}


def find_secrets(files: dict[str, str]) -> list[tuple[str, int, str, str]]:
    """Return (filename, line number, type, masked preview) for each secret found."""
    found = []
    for filename, text in files.items():
        for number, line in enumerate(text.splitlines(), start=1):
            for kind, pattern in PATTERNS.items():
                for match in re.finditer(pattern, line):
                    found.append((filename, number, kind, match.group()[:4] + "..."))
    return found
