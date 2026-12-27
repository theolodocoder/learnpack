def needs_rehash(stored: str, min_iterations: int) -> bool:
    """Return True if this record is weaker than today's setting or can't be read."""
    # TODO: split the record, check the algorithm, compare the iterations as numbers
    return False


if __name__ == "__main__":
    print(needs_rehash("pbkdf2_sha256$1000$ab$cd", 600_000))  # want True
