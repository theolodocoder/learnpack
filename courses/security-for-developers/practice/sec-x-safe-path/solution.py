from pathlib import Path


def safe_path(base: Path, user_path: str) -> Path:
    """Return the full path of user_path inside base, or raise ValueError."""
    base = base.resolve()
    full = (base / user_path).resolve()
    if base not in full.parents:
        raise ValueError("path is outside the allowed folder")
    return full
