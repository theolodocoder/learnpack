## Goal

Build a module that signs people up, logs them in, keeps them logged in, and stops them from reading each other's data. Join the pieces you wrote in this section and prove with tests that they hold.

## Requirements

A Python package with no web framework, so you can test it quickly:

- `sign_up(name, password)` applies the password rules and stores a salted, slow hash.
- `login(name, password, now)` returns a new session token, or the same failure for a wrong name and a wrong password.
- Failed logins are limited per account, for a limited time.
- Sessions have an idle limit, an absolute limit and a real logout.
- `get_note(token, note_id, now)` and `delete_note(token, note_id, now)` check the owner through one permission function.
- Time is always passed in as `now`.

Use Argon2id through `argon2-cffi` (free: `pip install argon2-cffi`). If you can't install it, use `hashlib.pbkdf2_hmac` with 600,000 rounds and say so in the README.

## Step by step

1. **Start with the data.** Three dicts are enough: users, sessions, notes.
2. **Passwords.** Write `sign_up` and a private `check_password`. Test that the stored text doesn't contain the password, and that two users with the same password have different records.
3. **Login.** Check the throttle, then the password, then create the session. Record failures for unknown names too. For an unknown name, still hash the password against a fixed dummy record, so the reply takes about as long.
4. **Sessions.** Reuse your `Sessions` class. Make a new token at each login.
5. **Permissions.** Write one `can(user, action, note)` and call it from both note functions. A note that isn't yours gives the same answer as one that doesn't exist.
6. **Attack it.** Write the tests in the next part before you call it finished.

## Tests to include

| Test | Why |
|---|---|
| Tunde reads and deletes Amina's note, and both fail | The owner's test can't catch a missing check |
| A token still held after logout fails | Logout must work on the server |
| A token fails after the idle limit and after the absolute limit | Two separate checks |
| Six wrong passwords, then the right one, is refused, and works after the window | The throttle counts, and it ends |
| A wrong name and a wrong password give equal results | The form doesn't reveal accounts |

## Check yourself

- Delete the owner check from `can`. At least two tests should fail. If none do, your tests only log in as the owner.
- Search the code for `print` and logging calls. None may show a password or a token.
- Search for `==` next to a hash or token. Use a library's verify function or `hmac.compare_digest`.

## Stretch goals

- Raise the hash cost at the next login when the stored one is too low.
- End a user's other sessions when they change their password.
- Put a small web API in front, with `HttpOnly`, `Secure` and `SameSite` cookies.
