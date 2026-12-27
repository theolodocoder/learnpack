# Dependencies you can trust

Kasuwa's requirements file lists 12 packages. Installed, that becomes 70, written by people nobody on the team has met. In September 2025 a worm called Shai-Hulud got into npm, the JavaScript package registry. CISA, the US cyber security agency, reported that it compromised over 500 packages. It searched each infected machine for tokens, then used them to publish infected versions of that developer's own packages.

An attack that reaches you through something you depend on is called a **supply chain attack**. OWASP ranks supply chain failures third in its Top 10:2025.

## Installing can run code

Many people think a package does nothing until they import it. In fact npm packages can have install scripts, and Python source packages can run code while they're being built. That code runs as **you**, with your files, your tokens and your SSH keys.

So adding a package is a decision to trust its authors, and everyone who can publish as them.

## Before you add one

First ask whether you need it. Twenty lines of your own may be cheaper than a package you must watch for years. If you do need it, spend two minutes:

| Check | Warning sign |
|---|---|
| The exact name, copied from the project's own site | One letter off a famous package |
| Its age and history | First released last week |
| Who maintains it, and when they last did | No repo, or nobody has answered for years |
| What it pulls in | A small helper with 40 dependencies |

Attackers register names that look like popular ones (**typosquatting**): `reqeusts` for `requests`. They also register names that AI assistants invent. If an assistant suggests a package you don't know, look it up before you install it. The fact that the name exists proves nothing, because the attacker may have made it exist.

## Pin, lock, verify

`requests>=2.0` means "whatever is newest when this runs". Your laptop, CI and production may each get something different, and a poisoned release reaches you automatically.

- **Pin** exact versions: `requests==2.32.3`.
- **Lock** everything. A lockfile (`package-lock.json`, `uv.lock`, `poetry.lock`) records the exact version of every package, including the ones your packages need. Commit it.
- **Install from the lock** in CI: `npm ci`, or `uv sync --locked`. These stop if the lockfile and the project disagree.
- **Verify hashes.** A hash is a fingerprint of the file. If the file changes, the hash no longer matches and the install stops. npm lockfiles include hashes. With pip, run `pip install --require-hashes -r requirements.txt`.

Finding loose lines is simple:

```python
requirements = ["flask==3.0.3", "requests>=2.0.0", "rich", "# dev tools"]

for line in requirements:
    if not line.startswith("#") and "==" not in line:
        print("not pinned:", line)
# not pinned: requests>=2.0.0
# not pinned: rich
```

## Wait a few days

Poisoned releases are often found and removed within hours or days. If you never install something published today, you miss most of them:

```
pip install --uploaded-prior-to P3D requests      at least 3 days old
npm config set min-release-age 3                  the same idea, in days
```

You need a recent version of pip or npm for these.

**The exception is an urgent security fix.** If a flaw in the version you run is being attacked now, waiting is the bigger risk. Read the release notes, take that one update early, and go back to waiting for the rest.

## Look for known flaws

Old versions collect public flaws. Tools compare your list with a database of them:

- `pip-audit` checks a Python project from the command line or CI. `npm audit` does this for npm.
- Dependabot on GitHub watches the repo and opens a pull request with the fix.
- OSV (`osv.dev`) is a free database you can search by package.

Under the hood they ask one question: is your version older than the first fixed one? Compare versions as numbers, since text gets it wrong:

```python
def number(version):
    return tuple(int(part) for part in version.split("."))

print("1.9.0" < "1.10.0")                  # False
print(number("1.9.0") < number("1.10.0"))  # True
```

> **Note:** real version numbers can also have parts such as `rc1` or `.post2`. In real Python code, use `Version` from the `packaging` library.

A finding isn't always urgent. The lesson *Patch what matters first* shows how to sort them. And remove packages you no longer use. That fixes every flaw in them for good.

## Protect your side

If you publish packages, or just have a registry login, you're a target too. In the September 2025 attack that the video describes, the maintainer of some very popular npm packages was fooled by a fake "update your 2FA" email. Use a passkey or security key for npm, PyPI and GitHub. Give CI tokens the smallest scope and a short life. Keep production keys off the machine where you try out new packages.

## Common mistakes

- **Pinning and never updating.** You're then safe from new attacks and open to every old one. Update on a schedule, such as every two weeks.
- **Merging update pull requests without a look.** Check what changed and how old the release is. Let your tests run first.
- **Running `npm install` in CI.** It can change versions. `npm ci` installs exactly what the lockfile says.

## Remember

- Installing a package can run its code with your rights.
- Check the name, pin the version, commit the lockfile, verify hashes.
- Let new releases age a few days, except for urgent security fixes.
- Scan for known flaws, and remove what you don't use.
