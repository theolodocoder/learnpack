# Patch what matters first

The scanner at Kasuwa finishes and reports 214 vulnerabilities, 31 of them "critical". The team can handle perhaps five this week. Lerato starts at the top of the list, with a 9.8 on a test machine that nobody outside can reach. Further down sits a 7.5 on the public login server, and attackers have been using that one for a month.

A severity score says how bad a flaw could be **in general**. It doesn't know where your server stands or whether anyone is using the flaw.

## Why this is worth getting right

In Verizon's 2026 DBIR, exploiting a vulnerability was the most common way in, at 31% of breaches. The same report found that organisations took a median of 43 days to fully fix flaws that were already known to be exploited, and that only 26% of those were fully fixed in 2025.

So flaws that attackers are using stay open for weeks. A small team that fixes those quickly is doing better than most.

## Four questions

In June 2026 the US cyber security agency CISA told government agencies to stop treating every flaw alike. Its directive BOD 26-04 asks four yes-or-no questions:

| Question | How to find out |
|---|---|
| Is the system **exposed** to the internet? | Your own diagram or cloud console |
| Is the flaw in **KEV**? | Search CISA's catalogue |
| Can the attack be **automated**? | CISA adds this to the public record of most flaws |
| Does it give **total control**? | Same record. The other answer is "partial" |

**KEV** is the Known Exploited Vulnerabilities catalogue. CISA adds a flaw when there's evidence that attackers have used it. In December 2026 it held 1,867 entries, a small part of all known flaws. Being on the list is strong evidence that the flaw matters. Being absent proves little, because nobody sees every attack.

## From answers to a deadline

This is CISA's table, in calendar days:

| In KEV | Automatable | Total control | Exposed | Not exposed |
|---|---|---|---|---|
| yes | yes | yes | 3 | 3 |
| yes | yes | no | 3 | 14 |
| yes | no | yes | 3 | 14 |
| yes | no | no | 14 | 14 |
| no | yes | yes | 3 | 60 |
| no | yes | no | 14 | 60 |
| no | no | yes | 14 | next upgrade |
| no | no | no | 60 | next upgrade |

You can read it without memorising it. For an exposed system, count the other yes answers: two or more means 3 days, one means 14, none means 60. For an internal system, being in KEV is what makes it urgent.

```python
def exposed_deadline(in_kev, automatable, total_control):
    yes = in_kev + automatable + total_control  # True counts as 1
    return 3 if yes >= 2 else 14 if yes == 1 else 60

print(exposed_deadline(True, True, False))   # 3
print(exposed_deadline(True, False, False))  # 14
print(exposed_deadline(False, False, False)) # 60
```

The directive binds US federal agencies only. For everyone else it's a free, tested starting point. If your customers or regulators set stricter limits, follow those.

Back to Lerato's list. The 9.8 on the internal test machine isn't in KEV. Even with "automatable" and "total control" it gets 60 days. The 7.5 on the public login is in KEV, so it gets 14 days at most, and 3 if either of the other answers is yes. The order flips.

## Turn deadlines into a queue

The clock starts when you learn about the flaw. Add the days, sort by due date, and look at the top each morning:

```python
from datetime import date, timedelta

found = [("login server", date(2026, 12, 20), 3), ("test machine", date(2026, 12, 1), 60)]
today = date(2026, 12, 27)

for name, day, limit in sorted(found, key=lambda f: f[1] + timedelta(days=f[2])):
    left = (day + timedelta(days=limit) - today).days
    print(name, left)
# login server -4
# test machine 34
```

Minus four means four days overdue. Someone should be working on it now, or have written down why not.

Facts change, so run it again when they do. If a flaw joins KEV, or an internal service becomes public, the deadline moves.

## When you can't patch yet

Sometimes no patch exists, or it breaks something. You still have choices, best first:

1. Take the system off the internet or put it behind a login that's separate from the flawed part.
2. Switch off the feature that has the flaw.
3. Block the attack in front, for example with a rule in a web application firewall. Treat this as a short delay, since attackers find ways round such rules.

Write down what you did and when you'll check again.

## Also ask: are we already too late?

A patch closes the door. It doesn't remove someone who's already inside. For its fastest cases, the ones in KEV with total control and a 3-day limit, CISA also requires a check of the system for signs of a break-in. Do the same: look for new admin accounts, strange logins, unknown processes and unexpected outbound traffic. If you find something, go to *The first hour of an incident*.

## Common mistakes

- **Sorting by score alone.** Exposure and real-world use decide the order. The score helps with ties.
- **No list of what you run.** You can't patch a server you forgot. Keep an inventory with an owner for each system.
- **Closing the ticket when the patch is merged.** It's done when the fixed version is running everywhere. Check the live version.

## Remember

- Ask four things: exposed, in KEV, automatable, total control?
- Known exploited and exposed comes first, whatever the score.
- No patch? Take it offline or switch the feature off.
- For the most urgent ones, also look for signs that someone got in.
