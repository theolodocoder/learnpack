import re
from urllib.parse import urlsplit

IMAGE = re.compile(r'!\[[^\]]*\]\(([^\s)]*)[^)]*\)')  # group 1 is the URL


def drop_images(markdown: str, allowed_hosts: set[str]) -> str:
    """Remove Markdown images that aren't https on an allowed host."""
    def keep_or_drop(match):
        try:
            url = urlsplit(match.group(1))
        except ValueError:  # a URL that can't be parsed isn't on the list
            return ""
        return match.group() if url.scheme == "https" and url.hostname in allowed_hosts else ""

    return IMAGE.sub(keep_or_drop, markdown)
