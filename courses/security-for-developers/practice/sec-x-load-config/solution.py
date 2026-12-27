def load_config(env: dict[str, str], required: list[str]) -> dict[str, str]:
    """Return the required settings, or raise ValueError naming the missing ones."""
    missing = [name for name in required if not env.get(name, "").strip()]
    if missing:
        raise ValueError(f"missing settings: {', '.join(missing)}")
    return {name: env[name] for name in required}
