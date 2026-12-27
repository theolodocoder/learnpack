from solution import thumb_args


def rejects(filename):
    try:
        got = thumb_args(filename)
    except ValueError:
        return
    raise AssertionError(f"{filename!r} should raise ValueError, got {got}")


def test_returns_a_list_with_one_item_per_argument():
    for name in ("goat.png", "2026-12_Lagos.v2.jpg"):
        got = thumb_args(name)
        want = ["convert", name, "-resize", "200x200", f"thumbs/{name}"]
        assert got == want, f"want {want}, got {got}"


def test_a_name_that_looks_like_an_option_is_rejected():
    rejects("-x.png")


def test_shell_characters_and_folders_are_rejected():
    for name in ("a.png; rm -rf .", "a;b.png", "$(id).png", "my goat.png", "../a.png", "a/b.png"):
        rejects(name)


def test_a_trailing_newline_is_rejected():
    rejects("goat.png\n")


def test_other_file_types_are_rejected():
    for name in ("", ".png", "goat", "goat.svg", "goat.png.exe", "goatpng"):
        rejects(name)
