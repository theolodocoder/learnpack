import re

ENDINGS = (".py", ".md", ".toml", ".json", ".yml", ".sql")


def looks_like_path(span):
    if " " in span or "://" in span:
        return False
    return "/" in span or span.endswith(ENDINGS)


def stale_refs(text, files):
    """Return the backticked paths in `text` that aren't in the repo."""
    stale = []
    for span in re.findall(r"`([^`\n]+)`", text):
        folder = span.rstrip("/") + "/"
        exists = span in files or any(path.startswith(folder) for path in files)
        if looks_like_path(span) and not exists and span not in stale:
            stale.append(span)
    return stale
