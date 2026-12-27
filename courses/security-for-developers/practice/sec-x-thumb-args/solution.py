import re

NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\.(png|jpg)")


def thumb_args(filename: str) -> list[str]:
    """Return the argument list for a thumbnail, or raise ValueError for a bad name."""
    if not NAME.fullmatch(filename):  # fullmatch: "$" would allow a trailing newline
        raise ValueError("filename not allowed")
    return ["convert", filename, "-resize", "200x200", f"thumbs/{filename}"]
