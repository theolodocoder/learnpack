def password_problems(password: str, username: str, blocklist: set[str], has_mfa: bool) -> list[str]:
    """Return "too short", "too common" and "contains username" as they apply, in that order."""
    problems = []
    # TODO: replace this old-fashioned rule with the three in the task
    if password == password.lower():
        problems.append("needs a capital letter")
    return problems


if __name__ == "__main__":
    print(password_problems("four goats cross the road", "amina", {"password"}, False))  # want []
