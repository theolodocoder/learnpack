# Show a review without running it

Reviews on a product page come from strangers. Build the HTML safely.

```python
def render_comment(author: str, text: str, link: str) -> str: ...
```

Return exactly this shape, on one line:

```
<div class="comment"><b>AUTHOR</b><p>TEXT</p><a href="LINK">website</a></div>
```

- Escape `author`, `text` and `link` with `html.escape`, which also escapes quotes by default.
- Keep the link only if it starts with `http://` or `https://`, ignoring upper and lower case. Otherwise leave out the whole `<a ...>website</a>` part. An empty link is left out too.
- Don't delete or change the visitor's words in any other way.

## Example

```python
render_comment("Kofi", "Good rice", "https://kofi.example")
# '<div class="comment"><b>Kofi</b><p>Good rice</p><a href="https://kofi.example">website</a></div>'
render_comment("Eve", "<script>alert(1)</script>", "javascript:alert(1)")
# '<div class="comment"><b>Eve</b><p>&lt;script&gt;alert(1)&lt;/script&gt;</p></div>'
```
