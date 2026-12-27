def plan_problems(steps):
    """Return (id, problem) pairs for every problem in the plan."""
    problems = []
    seen = set()
    for step in steps:
        if not step["check"]:
            problems.append((step["id"], "no check"))
        if len(step["files"]) > 3:
            problems.append((step["id"], "too many files"))
        if any(needed not in seen for needed in step["depends_on"]):
            problems.append((step["id"], "wrong order"))
        seen.add(step["id"])
    return problems
