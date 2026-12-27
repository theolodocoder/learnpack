import html


def render_comment(author: str, text: str, link: str) -> str:
    """Return the comment as safe HTML. Drop links that aren't http or https."""
    anchor = ""
    if link.lower().startswith(("http://", "https://")):
        anchor = f'<a href="{html.escape(link)}">website</a>'
    return f'<div class="comment"><b>{html.escape(author)}</b><p>{html.escape(text)}</p>{anchor}</div>'
