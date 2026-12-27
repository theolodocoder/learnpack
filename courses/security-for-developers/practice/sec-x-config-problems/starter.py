DEFAULT_PASSWORDS = {"", "admin", "password", "changeme", "123456"}


def config_problems(config: dict) -> list[str]:
    """Return the unsafe settings, in the order given in the task."""
    problems = []
    if config["debug"]:
        problems.append("debug is on")
    # TODO: default admin password
    # TODO: cors allows any origin with credentials
    # TODO: insecure cookies (a missing setting is unsafe)
    return problems


if __name__ == "__main__":
    print(config_problems({"debug": True, "admin_password": "Admin", "cors_origins": [], "cors_credentials": False}))
