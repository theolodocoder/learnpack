from solution import render_comment


def check(args, want):
    got = render_comment(*args)
    assert got == want, f"for {args}\nwant {want}\ngot  {got}"


def test_a_normal_comment_keeps_its_link():
    check(("Kofi", "Good rice", "https://kofi.example/a?b=1"),
          '<div class="comment"><b>Kofi</b><p>Good rice</p><a href="https://kofi.example/a?b=1">website</a></div>')
    check(("Kofi", "Hi", "HTTP://kofi.example"),
          '<div class="comment"><b>Kofi</b><p>Hi</p><a href="HTTP://kofi.example">website</a></div>')


def test_script_tags_are_shown_as_text():
    check(("<img src=x onerror=alert(1)>", "<script>alert(1)</script>", ""),
          '<div class="comment"><b>&lt;img src=x onerror=alert(1)&gt;</b>'
          "<p>&lt;script&gt;alert(1)&lt;/script&gt;</p></div>")


def test_quotes_cannot_break_out_of_the_href():
    got = render_comment("Eve", "hi", 'https://x.example/" onmouseover="alert(1)')
    assert 'href="https://x.example/&quot; onmouseover=&quot;alert(1)"' in got, f"escape quotes in the link, got {got}"


def test_links_that_are_not_http_are_dropped():
    for link in ("javascript:alert(1)", "JavaScript:alert('http://x')", "data:text/html,hi", ""):
        got = render_comment("Eve", "hi", link)
        assert got == '<div class="comment"><b>Eve</b><p>hi</p></div>', f"drop the link {link!r}, got {got}"


def test_ordinary_symbols_are_kept_readable():
    got = render_comment("Amina", "5 < 6 & 7 > 3", "")
    assert "<p>5 &lt; 6 &amp; 7 &gt; 3</p>" in got, f"escape the symbols, don't delete them, got {got}"
