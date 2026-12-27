# Cross-site scripting (XSS)

A buyer leaves a review on Tunde's rice at Kasuwa. It says "Great quality", followed by a small script tag. The script is invisible on the page. For the next week, every trader who opens that product runs it in their own browser, logged in as themselves, and it quietly changes the bank account on their profile.

## Same bug, different place

In *SQL injection*, input became part of a database command. Here, input becomes part of a **page**. The browser can't tell your HTML from a stranger's, so it runs both.

```python
review = "<script>changeBankAccount()</script>"
print(f"<p>{review}</p>")
# <p><script>changeBankAccount()</script></p>
```

This is **cross-site scripting**, or XSS. It's first in the 2026 CWE Top 25. A script on your page can do whatever the visitor can: read what they see, click buttons and send requests in their name. The `HttpOnly` cookie flag stops it from copying the session, and it can still act while the page is open.

The dangerous text can arrive in three ways. It may be saved and shown to others (**stored**), sent back at once from a link (**reflected**), or put into the page by your own JavaScript (**DOM-based**). The fix is the same idea each time.

## Encode when you display

Turn the characters that mean something in HTML into harmless codes, at the moment you put a value in the page:

```python
import html

print(html.escape("<script>alert(1)</script>"))
# &lt;script&gt;alert(1)&lt;/script&gt;
print(html.escape('5 < 6 & "ok"'))
# 5 &lt; 6 &amp; &quot;ok&quot;
```

The visitor sees the text exactly as typed. Nothing is deleted and nothing runs.

Do this on **output**, because the right encoding depends on where the value lands:

| Where it lands | What to do |
|---|---|
| Between tags: `<p>HERE</p>` | HTML-escape |
| In an attribute: `title="HERE"` | HTML-escape, quotes included, and always write the quotes |
| In a link: `href="HERE"` | Check the scheme first, then HTML-escape |
| Inside a URL's query: `?q=HERE` | URL-encode with `urllib.parse.quote`, then HTML-escape |
| Inside a `<script>` block | Avoid it. Put data in an attribute and read it from there |

If you escape when saving instead, the stored text is right for one place and wrong for others. Your mobile app shows `&amp;`, and data that came in another way, such as an import, was never escaped at all.

Quotes matter in attributes. This value has no `<` in it:

```python
name = '" onmouseover="alert(1)'
print(f'<img alt="{html.escape(name, quote=False)}">')
# <img alt="" onmouseover="alert(1)">
print(f'<img alt="{html.escape(name)}">')
# <img alt="&quot; onmouseover=&quot;alert(1)">
```

In the first line the quote closed `alt` and added an event handler. Python's `html.escape` escapes quotes by default, so leave that on.

## Your framework does most of it

React, Vue, Angular, Django and Jinja (as set up in Flask) escape values in templates by default. Trouble starts at the **escape hatches**, which switch it off:

| Framework | Escape hatch |
|---|---|
| React | `dangerouslySetInnerHTML` |
| Vue | `v-html` |
| Django, Jinja | the `safe` filter, `mark_safe`, `Markup` |
| Plain JavaScript | `element.innerHTML = ...` (use `textContent`) |

Search for these in every review. Each needs a good reason.

Sometimes you do want HTML from users, for example in a rich-text editor. Then use a maintained **sanitizer**, a library that keeps a short list of safe tags and drops everything else. DOMPurify is the usual choice in JavaScript. Don't write one with regular expressions: browsers accept far stranger HTML than you'd expect.

## Links can be code

Escaping doesn't help here, because nothing in this value needs escaping:

```python
print(html.escape("javascript:alert(1)"))  # javascript:alert(1)
```

A link that starts with `javascript:` runs when clicked. Allow the schemes you want and drop the rest:

```python
def link_ok(url):
    return url.lower().startswith(("http://", "https://"))

print(link_ok("https://kofi.example"))   # True
print(link_ok("JavaScript:alert(1)"))    # False
print(link_ok("data:text/html,hello"))   # False
```

React and other frameworks don't fully handle this for you, so check any link that a user supplied.

## A second layer: content security policy

A **content security policy** (CSP) is a response header that tells the browser which scripts may run:

```
Content-Security-Policy: default-src 'self'; script-src 'self'; object-src 'none'
```

With this one, scripts load only from your own site and inline `<script>` blocks don't run. If someone finds a hole in your escaping, the browser still refuses the script. An old site often has many inline scripts, so start with `Content-Security-Policy-Report-Only`. It reports what would have been blocked and blocks nothing.

## Common mistakes

- **Removing `<script>` and calling it done.** `<img src=x onerror=...>` runs code with no script tag. Escape everything.
- **Escaping twice.** If the page shows `&lt;`, the value was escaped by you and again by the template. Let the template do it once.
- **Trusting "internal" pages.** An admin screen that shows customer messages is the best target there is, since admins have the most rights.

## Remember

- XSS is a stranger's text running as code in your visitors' browsers.
- Encode on output, for the place where the value lands.
- Keep your framework's escaping on, and review every escape hatch.
- Allow only `http` and `https` in links that users supply, and add a CSP as a second layer.
