import html


def render_comment(author: str, text: str, link: str) -> str:
    """Return the comment as safe HTML. Drop links that aren't http or https."""
    # TODO: escape all three values, and leave out unsafe links
    return f'<div class="comment"><b>{author}</b><p>{text}</p><a href="{link}">website</a></div>'


if __name__ == "__main__":
    print(render_comment("Eve", "<script>alert(1)</script>", "javascript:alert(1)"))
