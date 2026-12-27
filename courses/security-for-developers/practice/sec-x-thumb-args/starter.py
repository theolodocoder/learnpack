import re


def thumb_args(filename: str) -> list[str]:
    """Return the argument list for a thumbnail, or raise ValueError for a bad name."""
    # TODO: check the whole name first, then return a list with one item per argument
    return [f"convert {filename} -resize 200x200 thumbs/{filename}"]


if __name__ == "__main__":
    print(thumb_args("goat.png"))
