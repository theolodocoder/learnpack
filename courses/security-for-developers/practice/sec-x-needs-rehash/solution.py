def needs_rehash(stored: str, min_iterations: int) -> bool:
    """Return True if this record is weaker than today's setting or can't be read."""
    try:
        algorithm, iterations, _salt, _digest = stored.split("$")
        return algorithm != "pbkdf2_sha256" or int(iterations) < min_iterations
    except ValueError:
        return True
