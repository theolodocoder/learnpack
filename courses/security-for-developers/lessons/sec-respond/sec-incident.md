# The first hour of an incident

At 21:40 Maria sees Kasuwa's data export key being used from a country where the company has nobody. Her first thought is to wipe the server and start fresh. If she does, she'll never learn how they got in, what they read or whether they still have another way back.

A calm order helps more than speed. Decide on it now, while nothing is wrong.

## The order

| Step | What you do | Maria's case |
|---|---|---|
| 1. **Confirm** | Is this real? | The key's owner is asleep and didn't run an export |
| 2. **Tell** | Call the person in charge | Phones Amina and starts a shared timeline |
| 3. **Contain** | Stop it spreading | Revokes the key |
| 4. **Scope** | What did they touch, since when? | Reads the log for that key |
| 5. **Remove the cause** | Close the way in | The key was in an old script. Removes it |
| 6. **Recover** | Return to normal, and watch | New key with a smaller scope, extra alerts |
| 7. **Learn** | Write down what to change | Short review two days later |

Real incidents loop. While finding the scope you may discover a second key, and then you go back to contain that. NIST's current guide (SP 800-61r3, 2025) treats response as part of everyday security work and doesn't insist on one fixed list of steps. The video uses the older names for the same phases.

## Confirm quickly, tell early

Spend minutes on confirming, not hours. Ask the person whose account it is, on a channel the attacker can't read. If the email system may be compromised, phone.

Then tell the person in charge, even if you're only half sure. A false alarm costs a phone call. Silence can cost a legal deadline. Some laws give a company only a few days to report a leak of personal data, and what counts is decided by lawyers and managers. **Informing customers, police or the press isn't a developer's decision.** Your job is to give those people facts, early.

## Contain without destroying evidence

| Do | Avoid |
|---|---|
| Revoke the key, end the sessions, disable the account | Deleting the account and its history |
| Cut the machine off from the network | Wiping, reinstalling or switching it off first |
| Take a snapshot of the disk, copy the logs elsewhere | "Cleaning up" files that look odd |

Turning a machine off loses what's in its memory, which may be the only trace of the attacker. Isolate it instead and get help from someone who knows forensics.

> **Note:** if data is being stolen or destroyed right now, stopping it comes first, even if some evidence is lost. Watching an attacker to learn more is a job for experienced responders with approval, never a default.

## Find the scope

Everybody will ask what was taken. Answer from the logs. Take the key's ID and pull out all its events:

```python
events = [
    {"time": "20:58", "key": "k7", "ip": "198.51.100.23", "file": "customers", "status": 200},
    {"time": "20:55", "key": "k7", "ip": "198.51.100.23", "file": "payroll", "status": 403},
    {"time": "20:57", "key": "k1", "ip": "192.0.2.7", "file": "prices", "status": 200},
]

used = sorted((e for e in events if e["key"] == "k7"), key=lambda e: e["time"])
print("first use:", used[0]["time"])                             # first use: 20:55
print("read:", [e["file"] for e in used if e["status"] == 200])  # read: ['customers']
```

The payroll request was refused, so payroll wasn't read. That difference matters a lot to the people in it. Look at the first use as well: the attacker was there 45 minutes before Maria noticed.

Then follow the trail. Did that address use other accounts? Did the attacker create a user, a key or a scheduled job to come back with? If your logs don't go back far enough, say so. "We don't know before 1 December" is a useful fact.

## Keep a timeline

One person writes, with times in UTC. Keep facts apart from guesses:

```
20:55  FACT   k7 first used from 198.51.100.23, payroll refused
20:58  FACT   k7 read customers (all rows)
21:40  FACT   Maria sees the alert
21:46  FACT   k7 revoked by Maria
21:50  GUESS  key came from the old export script. Daniel is checking
```

It lets a new helper catch up in a minute, and it becomes the report. Hours later nobody remembers the order of events correctly.

## Recover, then learn

Bring systems back from a known good state, with the cause fixed first. If you restore a backup with the same hole, they'll be back. Watch closely for the next weeks.

In the review, ask what made this possible, and leave blame out of it. "Daniel was careless" changes nothing. "Our scanner doesn't check old scripts" gives you something to fix. Pick a few changes, each with an owner and a date.

## Prepare before you need it

- **A contact list** with phone numbers, kept somewhere that works when your systems don't.
- **The power to act.** Who may switch off the public site at 3 a.m.? Agree on it now.
- **Backups you've restored.** An untested backup is a hope. Ransomware gangs look for backups first, so keep one copy that your normal admin accounts can't change or delete.
- **A practice run.** Take an hour and talk through "our export key leaked".

## Common mistakes

- **Fixing in silence.** You lose help, time and the chance to warn customers.
- **Stopping after the first find.** Revoking one key when they'd made another. Search for ways back in.
- **Discussing it in a channel the attacker may read.** Use a separate one.

## Remember

- Confirm, tell, contain, scope, remove the cause, recover, learn.
- Revoke and isolate. Don't wipe.
- Write facts and guesses separately, with times.
- Legal and customer messages belong to the people in charge. Get facts to them early.
