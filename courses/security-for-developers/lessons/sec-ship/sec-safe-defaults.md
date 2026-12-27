# Safe defaults

Kasuwa launches a new admin panel. Somebody left debug mode on, so the first error page shows visitors the source code and the database address. The admin password is still `admin`. No clever attack is needed. The code had no bug at all. The settings did.

OWASP puts security misconfiguration second in its Top 10:2025. The fix is cheap: decide the safe setting once, make it the default, and let a program check it.

## The usual suspects

| Setting | Risky | Safe |
|---|---|---|
| Debug mode | On in production | Off unless someone turns it on locally |
| Admin accounts | `admin` / `admin` | No default account. Set it up at install |
| File storage | Public by default | Private. Share single files with short-lived links |
| Cookies | No flags | `Secure`, `HttpOnly`, `SameSite` |
| Database port | Open to the internet | Reachable only from the app |
| CORS | Any site, with credentials | A short list of your own sites |

**CORS** (cross-origin resource sharing) is how your server tells browsers which other sites may read its answers. `*` means any site, which is fine for a public, read-only API. The dangerous mix is any site **plus credentials** (cookies). Browsers refuse a literal `*` in that case, so some frameworks quietly send back whatever origin asked. Then every website your user visits can read their Kasuwa data.

Write the check once and run it before each release:

```python
def problems(config):
    found = []
    if config.get("debug", True):
        found.append("debug is on")
    if config.get("cookie_secure") is not True:
        found.append("cookie is not secure")
    return found

print(problems({"debug": False, "cookie_secure": True}))  # []
print(problems({}))  # ['debug is on', 'cookie is not secure']
```

An empty config counts as unsafe. If a setting is missing, assume the worst and make someone say otherwise.

## Least privilege

**Least privilege** means that each person, service and key can do what its job needs and no more. It decides how bad a mistake becomes. A stolen key that can only send SMS is a nuisance. A stolen admin key is a disaster.

| Who | Gets | Doesn't get |
|---|---|---|
| Report page's database account | Read on two tables | Write, delete |
| Backup job | Read data, add new backups | Delete old backups |
| New developer | The test environment | Production data |

Start from nothing and add what fails. Starting from "admin, to be safe" and trimming later rarely happens. Look again every few months: remove people who left, unused keys, sample apps and features nobody uses.

> **Note:** the video uses Google's Secret Manager for its examples. The idea is the same with any provider: grant access to the one secret, not to the whole project.

## Fail closed

Things break: a service times out, a file is missing, a reply is garbled. What does your permission check do then?

```python
def ask_service(user):
    raise TimeoutError("no answer")

def fails_open(user):
    try:
        return ask_service(user) != "denied"
    except TimeoutError:
        return True   # "don't bother the user"

def fails_closed(user):
    try:
        return ask_service(user) is True
    except Exception:
        return False

print(fails_open("eve"))    # True
print(fails_closed("eve"))  # False
```

To **fail closed** means that when the answer is unknown, the answer is no. The first version lets everyone in during an outage, and an attacker may be able to cause the outage. OWASP added this whole topic, handling unusual conditions badly, to its Top 10 in 2025 as number ten.

Fail closed for anything that protects something: permission checks, payment checks, signature checks. Other parts can fail softly. If "recommended products" is down, show the page without them. For systems where locking people out is itself dangerous, such as a fire door or a hospital screen, decide with the people responsible and write it down.

## Errors: say little, log much

An error page that shows a stack trace (the list of code lines that led to the error) gives away file paths, library versions and queries. Show the visitor a plain message with a reference number, and send the details to your log:

```python
import secrets

def handle(error):
    ref = secrets.token_hex(4)
    log_line = f"{ref} {type(error).__name__}: {error}"   # goes to the log
    return f"Something went wrong. Reference: {ref}"      # goes to the visitor

print("Reference" in handle(ValueError("db at 10.0.0.5")))  # True
print("10.0.0.5" in handle(ValueError("db at 10.0.0.5")))   # False
```

## Don't stop halfway

If a transfer takes money from one wallet and crashes before adding it to the other, the data is wrong, and someone will learn to cause that crash. Put steps that belong together in one **transaction**, so that either all of them happen or none do:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE wallet (name TEXT, naira INTEGER)")
db.execute("INSERT INTO wallet VALUES ('amina', 500)")
db.commit()

try:
    with db:  # commits at the end, or rolls back on an error
        db.execute("UPDATE wallet SET naira = naira - 200 WHERE name = 'amina'")
        raise RuntimeError("crash before the second half")
except RuntimeError:
    pass
print(db.execute("SELECT naira FROM wallet").fetchone())  # (500,)
```

## Common mistakes

- **Copying the tutorial's settings to production.** Tutorials switch protections off to keep things short.
- **`except: pass` around a security check.** The check fails and nobody ever hears of it. Deny and log.
- **Fixing settings by hand on the server.** The next deploy brings the old ones back. Keep configuration in the repo, without the secrets.

## Remember

- Make the safe setting the default, and check settings with a program before release.
- Give each person, service and key only what the job needs.
- If the check breaks, the answer is no.
- Visitors get a short message. The details go to the log.
