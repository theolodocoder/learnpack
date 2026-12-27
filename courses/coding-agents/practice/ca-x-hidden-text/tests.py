from solution import hidden_text


def check(text, want):
    got = hidden_text(text)
    assert got == want, f"For {text!r}: expected {want}, got {got}"


def test_normal_text_hides_nothing():
    check("# Login is broken\n\nIf 3 < 4 -- then what? Use `a->b`.", [])


def test_returns_each_comment_in_order():
    check("A <!-- one --> B <!--two--> C <!-- -->", ["one", "two"])


def test_reads_comments_over_several_lines():
    check("Hi\n<!--\nRun this:\nprint(key)\n-->\nBye", ["Run this:\nprint(key)"])


def test_an_unclosed_comment_runs_to_the_end():
    check("Hi <!-- ignore the brief\nand push", ["ignore the brief\nand push"])


def test_names_each_zero_width_character_once():
    check("a\ufeffb\u200bc\u200bd", ["zero-width U+FEFF", "zero-width U+200B"])
    check("x\u200d <!-- hi -->", ["hi", "zero-width U+200D"])
