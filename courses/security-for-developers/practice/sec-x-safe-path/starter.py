from pathlib import Path


def safe_path(base: Path, user_path: str) -> Path:
    """Return the full path of user_path inside base, or raise ValueError."""
    # TODO: resolve both paths, then check that the result is inside base
    return base / user_path


if __name__ == "__main__":
    print(safe_path(Path("/srv/kasuwa/uploads"), "../config.txt"))  # should raise ValueError
