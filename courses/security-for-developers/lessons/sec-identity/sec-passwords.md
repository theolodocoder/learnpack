# Store passwords so a leak hurts less

One morning Kasuwa's user table turns up on a public forum. An old backup was left in open storage. What happens next depends on a choice made long ago. If passwords were stored as typed, every trader's account is open now, and so is their email if they used the same password there. If they were stored well, the thief has a slow and expensive guessing job.

## Three ideas people mix up

| | What it does | Can it be undone? | Use it for |
|---|---|---|---|
| **Encoding** (Base64, hex) | Rewrites data in another alphabet | By anyone, no key needed | Putting bytes in text |
| **Encryption** (AES, TLS) | Scrambles data with a key | By anyone with the key | Data you need to read again |
| **Hashing** (SHA-256, Argon2id) | Makes a fixed-size fingerprint | No | Checking that two things match |

Encoding protects nothing:

```python
import base64

print(base64.b64decode("bWFuZ28yMDI2").decode())  # mango2026
```

You never need to read a user's password again. You only need to check that the one they typed matches. So passwords get hashed. If they were encrypted, whoever stole the table and the key would have them all.

## Why an ordinary hash is wrong here

SHA-256 is a good hash for checking files, and it's built to be fast. That speed helps an attacker, who takes a list of common passwords, hashes each one and looks for matches in the stolen table. The faster the hash, the more guesses per second.

It has a second problem. The same input always gives the same output:

```python
import hashlib

def fast_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()[:12]

print(fast_hash("mango2026") == fast_hash("mango2026"))  # True
```

Two users with the same password have the same hash, so cracking one cracks both. An attacker can even work out the hashes of common passwords in advance.

Password storage fixes both problems:

- A **salt** is a random value made for each user and mixed into the hash. The same password now gives a different result each time. The salt isn't secret. You store it beside the hash.
- A **slow hash** does its work many thousands of times, or uses a lot of memory, on purpose. One login takes a fraction of a second. A billion guesses take a very long time.

```python
import secrets
from kdf import pbkdf2_sha256  # the course's helper file

def slow_hash(password):
    salt = secrets.token_bytes(16)
    return pbkdf2_sha256(password, salt, 1000)

print(slow_hash(b"mango2026") == slow_hash(b"mango2026"))  # False
```

Same password, two different results, because each call made its own salt.

## What to use in a real project

OWASP's Password Storage Cheat Sheet (checked December 2026) gives this order:

| Choice | Minimum setting |
|---|---|
| **Argon2id**, the first choice | 19 MiB of memory, 2 passes, parallelism 1 |
| **scrypt**, if there's no Argon2id | N = 2^17, r = 8, p = 1 |
| **bcrypt**, for older systems only | Work factor 10 or more, passwords up to 72 bytes |
| **PBKDF2-HMAC-SHA256**, when FIPS rules apply | 600,000 rounds or more |

FIPS is a set of US government rules on approved cryptography. If nobody has told you it applies, it probably doesn't.

Use Argon2id through a maintained library, such as `argon2-cffi` in Python. Many web frameworks already do password storage for you, so check yours before you add anything.

> **Note:** the exercises use PBKDF2 because it needs nothing installed and works in the browser. The steps are the same with any of these: make a salt, hash slowly, store the settings, compare safely.

## Store the settings with the hash

Keep everything you need to check the password in one string:

```
pbkdf2_sha256$600000$9f3c...$b81e...
algorithm     cost   salt    hash
```

Computers get faster, so in a few years you'll want a higher cost. With the settings in each record, old and new can live together. When a user logs in with the right password, look at the cost. If it's too low, hash the password again with the new setting and save it. That's the only moment you have the real password.

## Compare without leaking time

`==` can stop at the first character that differs, so it takes slightly longer when more of the start matches. In some cases an attacker can measure that. Python has a function whose timing doesn't show where the difference is:

```python
import hmac

print(hmac.compare_digest(b"stored-hash", b"stored-hash"))  # True
print(hmac.compare_digest(b"stored-hash", b"stored-hasX"))  # False
```

Use it whenever you compare something secret, such as hashes, tokens or signatures.

The same caution applies to cryptography in general. Use TLS (the `https` layer) for data that travels, and well-known libraries for the rest. Code you invent will pass your tests and still be breakable in ways you can't see.

> **Note:** the Computerphile video is over ten years old. Its reasons for salting are still right. For the choice of algorithm, use the table above.

## Common mistakes

- **One salt for everyone.** Identical passwords then share a hash again. Make a new salt per password.
- **Lowering the cost because tests are slow.** Pass a low cost in tests only, and keep the safe number as the default.
- **Logging the password.** A log line with the login form in it undoes all of this. The lesson *Logs that catch an attack* shows how to prevent it.

## Remember

- Encoding hides nothing, encryption can be undone with the key, hashing only goes one way.
- Passwords need a slow hash and a new random salt each.
- Prefer Argon2id from a library, with OWASP's settings.
- Save algorithm, cost and salt with the hash so you can raise the cost later.
