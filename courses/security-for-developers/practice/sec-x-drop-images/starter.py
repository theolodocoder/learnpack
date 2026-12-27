import re
from urllib.parse import urlsplit

IMAGE = re.compile(r'!\[[^\]]*\]\(([^\s)]*)[^)]*\)')  # group 1 is the URL


def drop_images(markdown: str, allowed_hosts: set[str]) -> str:
    """Remove Markdown images that aren't https on an allowed host."""
    # TODO: use IMAGE.sub with a function that keeps or removes each image
    # TODO: parse the URL and compare its hostname
    return markdown


if __name__ == "__main__":
    print(drop_images("Hi ![a](https://evil.example/?d=42) there", {"img.kasuwa.example"}))
