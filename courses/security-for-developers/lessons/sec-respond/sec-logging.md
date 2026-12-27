# Logs that catch an attack

A trader calls Kasuwa: someone changed her bank account last Tuesday. Kofi opens the logs. They hold thousands of lines such as `INFO request handled` and nothing about who logged in or changed what. The attacker had tried passwords on forty accounts from one address. Every attempt went through the server, and nobody wrote it down.

OWASP ranks logging and alerting failures ninth in its Top 10:2025. Logs do two jobs: raise the alarm during an attack, and tell you afterwards what happened.

## What to log

For each event that matters, record five things: **who, what, when, from where, and the result**.

| Log these | Because |
|---|---|
| Logins, good and failed | Guessing shows up here |
| Denied access (403, wrong owner) | Someone is probing |
| Changes to passwords, MFA, email, bank details | This is what thieves do first |
| Admin actions and role changes | Few, powerful, easy to review |
| Large exports and deletions | Signs of theft or damage |

Use UTC for the time, so that logs from different servers line up.

## What never to log

Passwords, session IDs, access tokens, API keys, card numbers. A log is copied to other systems and read by many people, so anything in it is half public. Avoid private details you don't need as well.

If you must tell sessions apart, log a separate ID made for that purpose, or a hash of the session ID. Failed logins need care too: people sometimes type their password in the username box.

## One event, one line, as JSON

Here's a plain text log and a visitor with a clever username:

```python
username = "eve\n10:05 login ok user=admin"
print(f"10:04 login failed user={username}")
# 10:04 login failed user=eve
# 10:05 login ok user=admin
```

The second line is fake. The visitor wrote it. This is **log injection**, and it can hide an attack or blame someone else. JSON turns the line break into `\n`, so one event stays on one line:

```python
import json

print(json.dumps({"time": "10:04", "event": "login_failed", "user": username}))
# {"time": "10:04", "event": "login_failed", "user": "eve\n10:05 login ok user=admin"}
```

JSON also has named fields, so a program can search them without guessing. Most logging libraries can write JSON. Add a filter there that redacts fields with names such as `password` and `token`, so nobody has to remember.

## Two shapes of a password attack

Failed logins are normal. People mistype. What gives an attack away is the shape:

```
Brute force                      Password spraying
many tries, one account          one or two tries each, many accounts

amina  x x x x x x x             amina x   tunde x   kofi x
                                 maria x   daniel x  lerato x
count failures per ACCOUNT       count different accounts per ADDRESS
```

Spraying slips past a limit per account, since no single account gets many failures. So you need both counts:

```python
from collections import Counter

failed = [("amina", "198.51.100.23"), ("tunde", "198.51.100.23"),
          ("kofi", "198.51.100.23"), ("maria", "192.0.2.7"), ("maria", "192.0.2.7")]

per_account = Counter(user for user, _ in failed)
accounts_per_address = Counter(ip for _, ip in set(failed))
print(per_account.most_common(1))           # [('maria', 2)]
print(accounts_per_address.most_common(1))  # [('198.51.100.23', 3)]
```

`set(failed)` drops repeats, so each account counts once per address. Maria mistyped twice from her usual address. The other address is the one to worry about.

Real detection adds a time window, such as "within five minutes". Five failures in a year mean nothing.

**The urgent case is a success straight after.** Failures tell you someone is trying. A good login from the same address a minute later tells you they may be in. Alert on that at any hour: end that user's sessions and check what was done.

Attackers also spread attempts over many addresses. Then the count per address stays low, and you look at the total number of failures across the site instead. Managed login services and bot protection help here.

## A log nobody reads detects nothing

An event becomes detection when a person hears about it. For each alert, decide:

- **Who gets it**, and where. A phone for urgent ones, a channel for the rest.
- **What they do.** Write two lines: "End the user's sessions. Call them on the number we have."
- **How often it may be wrong.** If an alert fires twenty times a day for nothing, people mute it, and the real one goes unread. Raise the threshold or delete the alert.

Start with three or four alerts you'd get up at night for. Then test them: fail to log in on purpose and see whether anyone is told.

Send logs to a separate system that your app can write to and can't delete from. Attackers often try to clear logs. Keep them long enough to look back, since break-ins may be found weeks later. In Mandiant's M-Trends 2026 report the median was 14 days.

## Common mistakes

- **Logging the whole request.** It includes the password on the login form. Pick fields by name.
- **Logging only failures.** Without successful logins you can't see that the attacker got in.
- **Alerting on every failed login.** Alert on patterns.

## Remember

- Who, what, when, from where, result. As JSON, one line per event.
- No passwords, tokens or session IDs.
- Many failures on one account is brute force. One address on many accounts is spraying.
- A success after either is the alert that can't wait.
