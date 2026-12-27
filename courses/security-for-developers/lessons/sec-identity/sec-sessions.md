# Sessions and tokens

Kofi logs into Kasuwa at an internet café in Accra, sends an invoice, and clicks "Log out". The page says goodbye. The person at the next desk copied his cookie ten minutes earlier, pastes it into their own browser, and sees Kofi's invoices. Logging out only cleared Kofi's browser. The server still accepted the old cookie.

## A session ID is a temporary password

HTTP forgets you between requests. After login, the server makes a random **session ID**, remembers which user it belongs to, and sends it to the browser in a cookie. The browser returns it with each request. Whoever holds that ID **is** that user until it stops working.

So it must be impossible to guess:

```python
import secrets

session_id = secrets.token_urlsafe(32)
print(len(session_id))  # 43
```

Never use the `random` module, a counter, or anything built from the user's name or the time. Those can be predicted.

## Give it a short, controlled life

| Event | What the server does |
|---|---|
| Login | Makes a new ID. Never keeps one the browser already had |
| A change of rights, such as entering admin mode | Swaps the ID for a new one |
| Nothing happens for a while | Ends it (**idle limit**) |
| It has existed too long, even if busy | Ends it (**absolute limit**) |
| Logout | Deletes it on the server, then clears the cookie |
| Password change | Ends the user's other sessions |

Why a new ID at login? An attacker can sometimes plant an ID in your browser before you log in. If the server keeps it, the attacker already knows your session. This is called **session fixation**, and a new ID stops it.

Both limits are small checks:

```python
def is_live(session, now, idle=1800, absolute=28800):
    return now - session["seen"] < idle and now - session["created"] < absolute

print(is_live({"created": 0, "seen": 1000}, now=1500))    # True
print(is_live({"created": 0, "seen": 1000}, now=3000))    # False
print(is_live({"created": 0, "seen": 28700}, now=28800))  # False
```

Choose limits by risk. A bank may end a session after minutes. A recipe site can wait weeks.

## Three cookie flags

```
Set-Cookie: session=...; HttpOnly; Secure; SameSite=Lax
```

- `HttpOnly`: scripts on the page can't read the cookie. If a script is injected, it can't copy the session.
- `Secure`: the cookie is sent only over HTTPS.
- `SameSite`: limits when the cookie is sent on requests that start on another site. `Lax` is a sensible default.

`SameSite` helps against **CSRF** (cross-site request forgery). In that attack, a page on another site makes the visitor's browser send a request to yours, and the cookie goes along with it. For forms that change something, add a second defence: a **CSRF token**, a random value your page includes in the form and your server checks. The other site can't read it. Django, Rails, Laravel and others have this built in, so keep it on. And never change data on a `GET` request, because `Lax` still sends the cookie when someone follows a link.

## Signed tokens

Some systems use a **JWT** (JSON Web Token). Instead of looking up an ID, the server checks a signature on data the client carries:

```
header.payload.signature
{"alg":"HS256"} . {"user":"kofi","exp":1767000000} . (HMAC of the first two)
```

An HMAC is a hash mixed with a secret key. Only someone with the key can make a valid one. Check in this order:

1. **Algorithm.** Decide on the server which one you accept. The header is written by whoever sent the token, and a famous attack sets it to `none`.
2. **Signature.** Compare with `hmac.compare_digest`.
3. **Expiry.** Only now read the payload and check `exp`.

Anyone can read the payload. It's encoded, not encrypted:

```python
import base64
import json

payload = base64.urlsafe_b64encode(json.dumps({"user": "kofi"}).encode())
print(json.loads(base64.urlsafe_b64decode(payload)))  # {'user': 'kofi'}
```

So put no secrets or private details inside. In real projects use a maintained library such as PyJWT and name the allowed algorithm when you call it. RFC 8725 collects the best practices.

## Which one to choose

| | Session ID | Signed token |
|---|---|---|
| Server looks something up on each request | Yes | No |
| Can be ended at once | Yes, delete it | Hard. It works until it expires |
| Good for | A website with its own login | Short-lived calls between services |

For a normal web app, plain sessions are the simpler and safer choice. If you use tokens, keep them short-lived, minutes rather than days.

## Common mistakes

- **Logout that only clears the cookie.** Delete the session on the server too, or a copy keeps working.
- **Putting the session ID in a URL.** It ends up in history, logs and shared links. Use a cookie.
- **Reading the token before checking it.** Code that takes `user` from the payload first will trust a forged one.

## Remember

- A session ID is a password with a short life. Make it with `secrets`.
- New ID at login, idle limit, absolute limit, real logout on the server.
- Set `HttpOnly`, `Secure` and `SameSite`, and keep your framework's CSRF protection on.
- For signed tokens: algorithm, signature, expiry, in that order. The contents are readable.
