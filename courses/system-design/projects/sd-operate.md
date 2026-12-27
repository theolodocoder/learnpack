**Goal:** a one-page design doc, one diagram, and a small working core for the riskiest part. This is the piece to show in a portfolio or talk through in an interview.

## Choose one

1. **Ticket sales for a sold-out show.** 80,000 people want 5,000 seats at 10:00. Fair, and never oversold.
2. **A food-ordering backend.** Customers order, restaurants accept, riders deliver. An order must never be lost or charged twice.
3. **Document Q&A with an LLM.** A company uploads its documents, and staff ask questions and get answers with sources. Costs must stay under control.

You choose the traffic figures. Write them down as assumptions.

## What to deliver

- **`design.md`**, one to two pages, with these sections: Context, Goals, Non-goals, Design, Alternatives, Risks, Success measures. Your `check_doc` from the last exercise should return `[]` for it.
- **One diagram** in the Design section.
- **A small runnable core**, standard library only, for the part most likely to go wrong. Usually that is one function and its tests, not a whole app.

## Plan

1. **Requirements.** Three features, two non-goals, two measurable targets. One of the targets is an SLO.
2. **Estimate** only what could change the design, and write the decision next to it.
3. **Simple version.** Entities, endpoints, tables, the top three queries and their indexes. One app, one database. It must work from start to end on paper before you go on.
4. **Additions.** For each extra component: "We add X because target Y fails when Z."
5. **Failure.** Say what the user sees when the database, the cache and one outside service are down.
6. **Trade-offs, cost and limits.** Two rejected alternatives, a monthly cost with a source for each price, and what breaks first at ten times the traffic.
7. **Core.** Choose the riskiest rule in the design. Write the test that would catch it breaking, then the code.
8. **Read it aloud** to someone, or to an empty room, in ten minutes.

## Check yourself

LearnPack cannot grade a free-form design, so you have to do it. Compare yours with the example below, section by section. Then ask someone to find the weakest sentence in it.

- Remove one component from your design. Which target fails? If none does, leave it out.
- For each choice, can you say what would change your mind?
- Do the numbers agree with each other from section to section?

## Example design doc: visit reminders for a clinic group

This is an example of the level of detail to aim for. It is not one of the three choices. The company and its figures are invented, and the prices are round examples.

### Context

Sahel Care runs 60 clinics in northern Nigeria with about 12,000 booked visits a day. Around one in five patients does not come. Staff phone patients by hand, and most clinics have stopped because it takes too long. The bookings are already in one Postgres database.

### Goals

- Send each patient one text message (SMS) about 24 hours before the visit.
- Let a patient cancel by replying NO, which frees the time for somebody else.
- Show clinic staff which patients could not be reached.
- **SLO:** over 30 days, 99.5% of reminders are handed to the SMS provider at least 20 hours before the visit.
- **Rule:** no patient gets the same reminder twice because our planner or worker ran twice.

### Non-goals

- WhatsApp and voice calls. Many patients have basic phones, so SMS comes first.
- Choosing a new time by SMS. Staff do that by phone.
- Reminders for visits booked less than 24 hours ahead. The patient has just spoken to us.

### Design

**Estimate.** 12,000 messages a day is 0.14 a second on average. If all are planned in one hour each morning, it is about 3.3 a second. Storing them takes about 2 GB a year at 500 bytes each. So one database and one worker are enough, and a separate queue system is not needed.

```text
            +-------------------------------+
staff ----> | clinic app (existing)         |
            +-------------------------------+
                 |                  ^
                 v                  | NO replies (webhook)
            +-------------+         |
            | Postgres    |    +--------------+
            | reminders   |    | SMS provider | ---> patient
            +-------------+    +--------------+
                 ^                  ^
                 |  claim, mark     | send (key = reminder id)
            +-------------------------------+
            | worker: plan every 5 minutes, |
            | then send                     |
            +-------------------------------+
```

**Tables.** `appointments` exists already. The new table is `reminders (id, appointment_id, starts_at, status, attempts, lease_until)`, unique on `(appointment_id, starts_at)`. If a visit moves to another time, it gets a new reminder. If the planner runs twice, it does not.

**Top queries and their indexes**

| Query | Index |
|---|---|
| Visits starting in the next 24 hours | `appointments (starts_at)` |
| Next reminder to send | `reminders (status, id)` |
| Unreached patients for one clinic and day | `appointments (clinic_id, starts_at)`, then the unique index on `reminders` |

**Endpoints**

| Call | Notes |
|---|---|
| `POST /webhooks/sms-reply` | stores the provider's message id as unique, so a repeat does nothing |
| `GET /clinics/{id}/unreached?day=` | staff only, clinic checked against the login token |
| `POST /reminders/{id}/resend` | needs an `Idempotency-Key`, so a double click sends one message |

**Flow.** The planner adds reminders. The worker claims one with a 60-second lease, checks that the visit is not cancelled, sends the SMS with the reminder id as the provider's key and a 5-second timeout, and marks it sent. On a timeout or a 5xx it retries with backoff, up to 5 attempts within 2 hours. After that the reminder is `dead` and appears on the staff list.

**Why the worker is separate.** We add a worker because the clinic app's page times would suffer if the SMS provider were slow. Nothing else is added.

### Alternatives

- **Send at the moment the planner finds the visit, with no reminders table.** Less code. A crash halfway would lose messages or repeat them, and we could not tell which. Rejected because of the repeat rule.
- **A managed queue such as SQS instead of a table.** I chose the table because planning and marking use the same transaction as the bookings, and nobody here runs a queue yet. It costs us a query every few seconds on the main database. I would change my mind above about 500 messages a second, or if other teams needed the same events.
- **Do nothing and hire callers.** 12,000 calls a day at 2 minutes each is 400 hours of work a day.

### Risks

| What fails | What happens |
|---|---|
| SMS provider down for an hour | Reminders wait. We plan 24 hours ahead and promise 20, so there are 4 hours to recover |
| Postgres down | The clinic app is down too. The planner catches up by itself afterwards, because it looks at visits and not at missed runs |
| Worker crashes after sending | The lease ends and the message is sent again with the same key. If the provider ignores keys, a few patients get two |
| Wrong phone number | Reported as unreached. After two failures, staff are asked to correct it |
| Cache | There is none |

**Privacy.** The message has the clinic's name and the time, never the reason for the visit. A shared phone must not reveal it. Logs hold ids and no phone numbers.

**Cost.** 12,000 × 30 = 360,000 messages a month. At an example price of $0.01 each, that is $3,600, plus about $30 for the worker. The messages are nearly the whole cost, so the first saving to look at is skipping patients who have never missed a visit. Replace both prices with quotes before approval.

**First limit at ten times the traffic.** 33 messages a second in the busy hour. Our provider account allows 10 a second (an assumption, to confirm), so that breaks first, long before the database. The next step is to spread the planning over the whole day, which brings it to 1.4 a second.

### Success measures

- Missed visits fall from about 20% to 15% within three months, compared with 10 clinics that start later.
- The SLO above, on a dashboard, with an alert when the oldest waiting reminder is older than 1 hour.
- The number of patients who got the same reminder twice, checked every week.

### The core of the example

The riskiest rule is "plan every visit once, however often the planner runs". This is the code and its test:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE appointments (id INTEGER PRIMARY KEY, phone TEXT NOT NULL, starts_at INTEGER NOT NULL,
                           cancelled_at INTEGER);
CREATE INDEX appointments_start ON appointments (starts_at);
CREATE TABLE reminders (id INTEGER PRIMARY KEY, appointment_id INTEGER NOT NULL REFERENCES appointments(id),
                        starts_at INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'ready',
                        UNIQUE (appointment_id, starts_at));
""")
HOUR = 3600


def plan_reminders(now):
    """Create one reminder for each visit in the next 24 hours. Safe to run as often as you like."""
    with db:
        return db.execute(
            """INSERT INTO reminders (appointment_id, starts_at)
               SELECT id, starts_at FROM appointments
               WHERE starts_at > ? AND starts_at <= ? AND cancelled_at IS NULL
               ON CONFLICT DO NOTHING""", (now, now + 24 * HOUR)).rowcount


db.executemany("INSERT INTO appointments (phone, starts_at, cancelled_at) VALUES (?, ?, ?)",
               [("+234-1", 10 * HOUR, None), ("+234-2", 30 * HOUR, None), ("+234-3", 12 * HOUR, 0)])
assert plan_reminders(now=0) == 1            # only visit 1: visit 2 is too far off, visit 3 is cancelled
assert plan_reminders(now=0) == 0            # a second run creates nothing
assert plan_reminders(now=8 * HOUR) == 1     # visit 2 is now within 24 hours
db.execute("UPDATE appointments SET starts_at = ? WHERE id = 1", (20 * HOUR,))
assert plan_reminders(now=8 * HOUR) == 1     # visit 1 moved, so it needs a new reminder
print("ok")
```

It proves the unique constraint and the time window. It does not cover sending, which needs a test with a provider that fails, like the one in the checkout project.

## Stretch goals

- Write one architecture decision record for your biggest choice.
- Run your core against 1,000 random orders of events, with a fixed seed.
- Give your design to someone else and ask them to present it back to you.
