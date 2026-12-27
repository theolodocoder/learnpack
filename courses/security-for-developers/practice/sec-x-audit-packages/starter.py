import re


def audit(requirements: list[str], advisories: dict[str, str]) -> list[tuple[str, str]]:
    """Return (name, "unpinned" or "vulnerable") for each problem line, in file order."""
    problems = []
    for line in requirements:
        # TODO: skip comments and blank lines, and tidy the name
        name, _, version = line.partition("==")
        # TODO: report unpinned lines
        # TODO: this compares text, so "1.9.0" looks newer than "1.10.0"
        if name in advisories and version < advisories[name]:
            problems.append((name, "vulnerable"))
    return problems


if __name__ == "__main__":
    print(audit(["Flask_Login==1.9.0", "requests>=2.0.0"], {"flask-login": "1.10.0"}))
