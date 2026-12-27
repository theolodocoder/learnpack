import re

PATTERNS = {
    "aws key": r"AKIA",  # TODO: match the full key, not only the start
    # TODO: "github token" and "private key"
}


def find_secrets(files: dict[str, str]) -> list[tuple[str, int, str, str]]:
    """Return (filename, line number, type, masked preview) for each secret found."""
    # TODO: go through each file line by line and try every pattern
    return []


if __name__ == "__main__":
    fake = "AKIA" + "IOSFODNN7EXAMPLE"
    print(find_secrets({"app.py": f"KEY = '{fake}'"}))
