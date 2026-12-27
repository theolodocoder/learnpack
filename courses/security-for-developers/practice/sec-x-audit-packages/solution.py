import re


def clean_name(name: str) -> str:
    return name.strip().lower().replace("_", "-")


def number(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.strip().split("."))


def audit(requirements: list[str], advisories: dict[str, str]) -> list[tuple[str, str]]:
    """Return (name, "unpinned" or "vulnerable") for each problem line, in file order."""
    fixed_in = {clean_name(name): number(version) for name, version in advisories.items()}
    problems = []
    for raw in requirements:
        line = raw.split("#")[0].strip()
        if not line:
            continue
        name = clean_name(re.split(r"[=<>~]", line)[0])
        if "==" not in line:
            problems.append((name, "unpinned"))
        elif name in fixed_in and number(line.split("==")[1]) < fixed_in[name]:
            problems.append((name, "vulnerable"))
    return problems
