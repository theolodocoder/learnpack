def load_config(env: dict[str, str], required: list[str]) -> dict[str, str]:
    """Return the required settings, or raise ValueError naming the missing ones."""
    # TODO: collect the names that are missing or blank, and raise if there are any
    # TODO: this error would print every secret in env. Name the settings only.
    if not all(name in env for name in required):
        raise ValueError(f"bad config: {env}")
    return env


if __name__ == "__main__":
    print(load_config({"DB_URL": "sqlite://", "HOME": "/home/amina"}, ["DB_URL"]))
