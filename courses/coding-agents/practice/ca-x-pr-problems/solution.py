def pr_problems(pr, max_lines):
    """Return the problems with a pull request, in a fixed order."""
    kinds = pr["kinds"]
    problems = []
    if pr["lines_changed"] > max_lines:
        problems.append("too big")
    if "refactor" in kinds and "behaviour" in kinds:
        problems.append("mixed refactor and behaviour")
    if "behaviour" in kinds and "tests" not in kinds:
        problems.append("no tests")
    if not pr["evidence"].strip():
        problems.append("no evidence")
    return problems
