# Move slow work to a background job

After a booking, Seatly makes a PDF ticket and emails it. That takes three seconds, and the visitor watches a spinner the whole time. One evening the email provider goes down, and suddenly bookings fail too, although the seat and the payment were fine. The visitor needed one thing from that request: to know that the seat is theirs. The rest can happen a moment later.

## What belongs in the request

Ask what the user must know before you answer.

| Work | Where |
|---|---|
| Reserve the seat | in the request |
| Start the payment | in the request |
| Make and email the PDF ticket | background job |
| Tell the organiser's accounting tool | background job |
| Resize a new poster | background job |

A **job** is a saved note that says "do this later". A **worker** is a separate process that takes jobs and does them.

Do not move quick, reliable work out. Every job adds a state the user can notice ("where is my ticket?") and something to monitor.

## Start with a table

A **queue** holds the waiting jobs. You may have heard of Kafka, RabbitMQ or Amazon SQS. Start with a table in the database you already have.

```text
+-----+   one transaction    +-------------------+          +--------+
| app | -------------------> | bookings   jobs   | <------- | worker |
+-----+                      +-------------------+  claim   +--------+
                                                                | email
```

This is respectable. 37signals built Solid Queue on database tables, and in December 2023 it ran about 5.6 million jobs a day for their email product, HEY. That is an average of 65 a second.

It also solves a problem that a separate queue creates. If you save the booking and then send a message to another system, a crash between the two loses the message. In one database, **the booking and the job commit together**.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bookings (id INTEGER PRIMARY KEY, seat_id INTEGER UNIQUE)")
db.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY, payload TEXT, status TEXT DEFAULT 'ready')")

def book(seat_id):
    with db:   # both rows, or neither
        booking_id = db.execute("INSERT INTO bookings (seat_id) VALUES (?)", (seat_id,)).lastrowid
        db.execute("INSERT INTO jobs (payload) VALUES (?)", (f"email ticket {booking_id}",))

book(118)
try:
    book(118)                                   # the seat is taken
except sqlite3.IntegrityError:
    pass
print(db.execute("SELECT payload FROM jobs").fetchall())   # [('email ticket 1',)]
```

If you do need a separate queue later, keep this idea: write the message to an **outbox** table in the same transaction, and let a small process copy it to the queue.

## Leases: when a worker dies

Two workers must not take the same job, so claiming uses a conditional update, as with seats. In Postgres, `SELECT ... FOR UPDATE SKIP LOCKED` lets many workers claim at once without waiting for each other. SQLite does not have it, and allows one writer at a time anyway.

What if a worker takes a job and then crashes? The job would stay "running" for ever. So a claim is a **lease**: it ends after a set time, such as 60 seconds, and then another worker may take the job. Amazon SQS calls this the visibility timeout (30 seconds by default).

Make the lease longer than the job normally takes, or have the worker extend it while it is still busy. A worker whose lease has ended must not mark the job as done, because it may belong to somebody else by now.

## Jobs can run twice

Suppose the worker sends the email and crashes before it writes "done". The lease ends, and another worker sends the email again. This is **at-least-once delivery**, and nearly all queues work this way. So write every job so that a second run is harmless:

- Give the outside call an idempotency key, such as `ticket-email-booking-1`, if the provider supports one.
- Check first whether the result is already there ("PDF saved for booking 1?").
- Set values, do not add to them: `status = 'sent'`, never `count = count + 1`.

Some duplicates remain possible. A second ticket email is a small annoyance. A second charge is not, so give payments the strongest protection.

## Failures and dead letters

A job that fails goes back to the queue with a wait that grows, using the backoff from "Time out, then retry carefully". One that fails every time would go round for ever, so after a set number of attempts, mark it **dead** and alert someone. This store of failed jobs is often called a **dead-letter queue**. Fix the cause, then run them again.

## Watch the age of the oldest job

The number of waiting jobs says little by itself. 10,000 jobs may be two seconds of work or two days. The **age of the oldest waiting job** tells you how late you are. Alert on that.

Know too how long it takes to catch up. Only spare capacity reduces a backlog:

```python
arriving, capacity = 50, 100            # jobs per second
backlog = arriving * 3600               # workers were down for one hour
print(backlog / (capacity - arriving) / 60, "minutes")   # 60.0 minutes
```

A one-hour outage with twice the capacity you need takes another hour to clear. With only 10% to spare, it takes ten hours. During that time, handle urgent jobs first by giving them their own queue.

## Common mistakes

- **Putting the job in the queue before the booking commits, in another system.** The worker looks for a booking that is not there yet, or never will be.
- **Assuming each job runs exactly once.** Plan for twice.
- **Choosing Kafka for 50 jobs a second.** A table does that with one less system to run.
- **No alert on dead jobs.** The failures are recorded and nobody reads them.

## Remember

- Answer the user first, and put slow or unreliable work in a job.
- Start with a jobs table and commit the job with the data.
- Claims are leases, and jobs may run twice.
- After N failures: dead, and alert. Watch the age of the oldest job.
