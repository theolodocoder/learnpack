# Logins that survive guessing and phishing

Wanjiru from Kasuwa support gets a text: "Your account is locked, sign in here." The page looks right. She types her password, then the six-digit code from her phone. Ten seconds later someone else is logged in as her. Her password was strong and she had a second factor. Neither helped, because she handed both over.

A login has to survive two different attacks: guessing and tricking. They need different defences.

## Password rules that work

The US standards body NIST rewrote its advice on passwords in SP 800-63B-4 (July 2025). Many sites still do the opposite.

| Do | Don't |
|---|---|
| Require 15 characters, or 8 when a second factor is also used | Require a capital, a digit and a symbol |
| Allow at least 64 characters, spaces included | Cut long passwords short |
| Check new passwords against a list of common and leaked ones | Force a change every 90 days |
| Force a change when there are signs of a leak | Ask for hints or your first pet's name |
| Let people paste, so password managers work | Block paste |

The old rules push people into the same patterns. `Password1!` has a capital, a digit and a symbol, and it's one of the first things an attacker tries:

```python
def old_rules_ok(password):
    return (len(password) >= 8 and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password) and any(not c.isalnum() for c in password))

print(old_rules_ok("Password1!"))                 # True
print(old_rules_ok("four goats cross the road"))  # False
```

The second one is far harder to guess, and the old rules reject it.

## Slow down guessing

Count failed logins for each account and pause it after a few. NIST's upper limit is 100 failures in a row. Most sites stop much earlier, for example after 5 failures in 15 minutes.

```python
failures = {"amina": [0, 20, 45]}  # seconds at which logins failed

def blocked(account, now, limit=3, window=900):
    recent = [t for t in failures.get(account, []) if now - t < window]
    return len(recent) >= limit

print(blocked("amina", now=60))    # True
print(blocked("amina", now=1000))  # False
```

Two details matter:

- **Make the block temporary.** If three wrong guesses lock an account for good, anyone can lock Amina out by typing her name.
- **Watch the source too.** An attacker may try one common password on thousands of accounts, so no single account reaches its limit. Count failures per address as well. You'll detect this pattern in *Logs that catch an attack*.

Give the same answer for a wrong name and a wrong password: "Name or password is incorrect". Otherwise the form tells an attacker which accounts exist. Sign-up and password reset can leak the same fact, so use neutral wording there: "If that address has an account, we've sent a link."

## Codes can be phished too

A **second factor** (MFA) is a second proof beside the password. It stops an attacker who has only the password, which makes it well worth having. Still, the kinds differ:

| Second factor | Stops a stolen password? | Survives a fake login page? |
|---|---|---|
| SMS code | Usually. NIST marks it "restricted", since phone numbers can be hijacked | No |
| Code from an app | Yes | No |
| Push message to approve | Yes, unless the user taps yes by habit | No |
| Passkey or security key | Yes | **Yes** |

The first three fail on a fake page for the same reason. The person sees something and passes it on, and the fake page sends it to the real site within seconds.

## Passkeys

A **passkey** is a pair of keys made for one site. The private key stays with the user's device or password manager. The server stores only the public key, which is useless to a thief.

```
real site    -> "sign this random challenge"
browser      -> checks the site's real address, finds the matching passkey
user         -> unlocks with fingerprint, face or PIN
browser      -> returns a signature
server       -> checks it with the public key
```

On `kasuwa-login.example` the browser finds no passkey for that address, so there's nothing to hand over. The user doesn't have to spot the fake.

You don't write this yourself. Use your framework's or identity provider's support for WebAuthn, the web standard behind passkeys. Start with staff and admin accounts, then offer it to everyone.

## Protect the back door

Attackers also phone the help desk: "I lost my phone, can you reset my login?" If support can switch off a second factor after one friendly call, the account is only as strong as that call.

- Treat password resets and MFA resets as logins. They need proof as strong as the login itself.
- Call back on a number you already have. Don't use the one the caller gives.
- Tell the account owner whenever a factor is changed, on a channel the caller doesn't control.
- Nobody at Kasuwa ever asks for a code. Tell staff so, and mean it.

## Common mistakes

- **Adding MFA and leaving recovery weak.** Attackers go for the reset link instead.
- **Rejecting long passwords.** A 20-character limit punishes people who use password managers.
- **Clearing the failure count too easily.** Clear it after a good login for that account, not after a page reload.

## Remember

- Ask for length and check a blocklist. Drop symbol rules and scheduled changes.
- Limit failures for each account and for each source, for a limited time.
- Any code a person can read out can be phished. Passkeys can't be used on the wrong site.
- Guard resets as strongly as logins.
