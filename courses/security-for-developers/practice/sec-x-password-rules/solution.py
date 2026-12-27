def password_problems(password: str, username: str, blocklist: set[str], has_mfa: bool) -> list[str]:
    """Return "too short", "too common" and "contains username" as they apply, in that order."""
    problems = []
    lowered = password.lower()
    if len(password) < (8 if has_mfa else 15):
        problems.append("too short")
    if lowered in blocklist:
        problems.append("too common")
    if username and username.lower() in lowered:
        problems.append("contains username")
    return problems
