import re

ENDINGS = (".py", ".md", ".toml", ".json", ".yml", ".sql")


def stale_refs(text, files):
    """Return the backticked paths in `text` that aren't in the repo."""
    mentioned = re.findall(r"`([^`\n]+)`", text)
    # TODO: keep the ones that look like paths
    # TODO: drop the ones that exist as a file or a folder
    # TODO: list each stale path once
    return mentioned
