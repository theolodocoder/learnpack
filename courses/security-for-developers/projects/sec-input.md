## Goal

Below is a small notes app for Kasuwa's staff. It works, and it has four flaws, one from each lesson in this section. For each one: write a test that proves it, fix it, and explain it in one line.

The app runs in memory. Its disk and network are pretend, so nothing you do reaches a real system. Never deploy it.

## Set up

Make a new repo with these two files and run `python test_normal.py`. All four tests pass. They describe what must still work when you're done.

**notes.py**

```python
"""Kasuwa staff notes. Four flaws are planted here on purpose: never deploy this.

Everything is in memory. FILES is a pretend disk, DNS and WEB are a pretend network.
"""
import posixpath
import sqlite3
from urllib.parse import urlsplit

UPLOADS = "/srv/notes/uploads"
FILES = {
    "/srv/notes/uploads/prices.txt": "Rice 50kg: 82000",
    "/srv/notes/uploads-private/salaries.txt": "Kofi 290000, Maria 310000",
}

# Staff may import notes from these two hosts only.
IMPORT_HOSTS = {"prices.kasuwa.example", "old-supplier.example"}
DNS = {
    "prices.kasuwa.example": ["93.184.215.14"],
    "old-supplier.example": ["10.0.0.5"],  # this supplier's name now points inside our network
}
WEB = {
    ("93.184.215.14", "/today"): "Beans 1kg: 1900",
    ("10.0.0.5", "/admin"): "INTERNAL: payroll admin page",
    ("169.254.169.254", "/keys"): "INTERNAL: cloud server keys",
}


def resolve(host):
    """Pretend DNS: return every address of a host. An address resolves to itself."""
    return DNS.get(host, [host])


def fetch(address, path):
    """Pretend web request to one address."""
    return WEB.get((address, path), "404 not found")


class Notes:
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE notes (owner TEXT, title TEXT, body TEXT, link TEXT)")

    def add(self, owner, title, body, link=""):
        self.db.execute("INSERT INTO notes VALUES (?, ?, ?, ?)", (owner, title, body, link))

    def search(self, user, text):
        """Return (title, body) of this user's notes whose title contains text."""
        sql = f"SELECT title, body FROM notes WHERE owner = '{user}' AND title LIKE '%{text}%'"
        return self.db.execute(sql).fetchall()

    def page(self, user):
        """Return this user's notes as an HTML list."""
        rows = self.db.execute("SELECT title, body, link FROM notes WHERE owner = ?", (user,))
        items = ""
        for title, body, link in rows:
            source = f' <a href="{link}">source</a>' if link else ""
            items += f"<li><b>{title}</b> {body}{source}</li>"
        return f"<ul>{items}</ul>"

    def read_upload(self, name):
        """Return the text of an uploaded file."""
        path = posixpath.normpath(posixpath.join(UPLOADS, name))
        if not path.startswith(UPLOADS):
            raise ValueError("not an uploaded file")
        return FILES[path]

    def import_note(self, user, url):
        """Fetch a page and save it as a note."""
        if "localhost" in url or "127.0.0.1" in url:
            raise ValueError("address not allowed")
        parts = urlsplit(url)
        address = resolve(parts.hostname)[0]
        body = fetch(address, parts.path)
        self.add(user, "Imported", body, url)
        return body


if __name__ == "__main__":
    notes = Notes()
    notes.add("kofi", "Delivery", "Truck arrives Monday")
    print(notes.page("kofi"))
    print(notes.read_upload("prices.txt"))
    print(notes.import_note("kofi", "https://prices.kasuwa.example/today"))
```

**test_normal.py**

```python
"""What must keep working. Passes before and after your fixes."""
import unittest

from notes import Notes


class NormalUse(unittest.TestCase):
    def setUp(self):
        self.notes = Notes()
        self.notes.add("kofi", "O'Brien delivery", "Truck < 5 tonnes", "https://maps.example/a")
        self.notes.add("maria", "Salary talk", "Ask for 340000")

    def test_search_finds_a_title_with_a_quote(self):
        found = self.notes.search("kofi", "delivery")
        self.assertEqual(found, [("O'Brien delivery", "Truck < 5 tonnes")])

    def test_page_keeps_a_normal_link(self):
        self.assertIn('href="https://maps.example/a"', self.notes.page("kofi"))

    def test_reads_an_upload(self):
        self.assertEqual(self.notes.read_upload("prices.txt"), "Rice 50kg: 82000")

    def test_imports_from_an_allowed_host(self):
        body = self.notes.import_note("kofi", "https://prices.kasuwa.example/today")
        self.assertEqual(body, "Beans 1kg: 1900")


if __name__ == "__main__":
    unittest.main()
```

## Requirements

- `test_attacks.py`, with at least one test for each flaw. Each fails on the original app and passes after your fix.
- A fixed `notes.py`. `test_normal.py` still passes, unchanged.
- `FINDINGS.md`, with one line for each flaw: where it is, what an attacker gets, and what you changed.

## Step by step

1. **Read the whole file first.** Mark every place where a value from outside (`user`, `text`, `title`, `body`, `link`, `name`, `url`) reaches SQL, HTML, a path or a request.
2. **Take one flaw at a time.** Write the attack as a test that says what should happen. See it fail. Then fix.
3. **Commit after each fix**, so the history shows a test and its fix together.
4. **Look at the flaw's neighbours.** One function can be wrong in two ways. The page shows three values, and the import trusts both a name and an address.

A test for this kind of bug states the safe result:

```python
def test_search_only_returns_my_notes(self):
    self.notes.add("maria", "Salary talk", "Ask for 340000")
    found = self.notes.search("kofi", "...your attack text here...")
    self.assertEqual(found, [])
```

Rules for the import: staff may use only the hosts in `IMPORT_HOSTS`, over `https`, and only when every address of the host is public. One host on the list is no longer safe. Your fix should notice that without removing it from the list.

## Hints

Read these only if you're stuck.

- **Search:** what does a quote in `text` do to the SQL?
- **Page:** try a title with a tag, a link with a quote in it, and a link that isn't a web address.
- **Upload:** the check compares text. Which other folder on the pretend disk starts with the same letters?
- **Import:** look at `DNS` and `WEB`. Which entries should never be reachable?

## Check yourself

- Run your attack tests against the original `notes.py`. Every one must fail there. A test that passes on the broken app proves nothing.
- Your fix for the search shouldn't remove or replace any characters.
- Change the import test to use `http://169.254.169.254/keys` and `https://old-supplier.example/admin`. Both must be refused.

## Stretch goals

- Give the page a content security policy, and explain what it would still stop if you'd missed one escape.
- Store uploads under random IDs, so that no path ever comes from a user.
- Search one of your own projects for the same four patterns.
