DEFAULT_PASSWORDS = {"", "admin", "password", "changeme", "123456"}


def config_problems(config: dict) -> list[str]:
    """Return the unsafe settings, in the order given in the task."""
    problems = []
    if config["debug"]:
        problems.append("debug is on")
    if config["admin_password"].lower() in DEFAULT_PASSWORDS:
        problems.append("default admin password")
    if "*" in config["cors_origins"] and config["cors_credentials"]:
        problems.append("cors allows any origin with credentials")
    if not all(config.get(name) is True for name in ("cookie_secure", "cookie_httponly")):
        problems.append("insecure cookies")
    return problems
