from solution import drop_images

HOSTS = {"img.kasuwa.example"}


def check(text, want):
    got = drop_images(text, HOSTS)
    assert got == want, f"for {text!r}\nwant {want!r}\ngot  {got!r}"


def test_an_image_from_another_host_is_removed():
    check("Total ![x](https://evil.example/?d=PRIVATE) done", "Total  done")
    check('![x](https://evil.example/a.png "Rice")', "")


def test_an_image_from_an_allowed_host_is_kept():
    for text in ("See ![rice](https://img.kasuwa.example/r.png)!", '![rice](https://img.kasuwa.example/r.png "Rice")'):
        check(text, text)


def test_lookalike_hosts_are_removed():
    check("a![x](https://img.kasuwa.example.evil.example/)b", "ab")
    check("a![x](https://img.kasuwa.example@evil.example/)b", "ab")
    check("a![x](https://evil.example/img.kasuwa.example)b", "ab")


def test_images_that_are_not_https_are_removed():
    check("a![x](http://img.kasuwa.example/r.png)b", "ab")
    check("a![x](/r.png)b", "ab")


def test_each_image_is_judged_alone():
    check("![a](https://evil.example/1) ![b](https://img.kasuwa.example/2) ![](https://evil.example/3)",
          " ![b](https://img.kasuwa.example/2) ")


def test_plain_text_and_links_are_unchanged():
    text = "Hello! [shop](https://other.example) costs 5 * 3 [note] (really)"
    check(text, text)
