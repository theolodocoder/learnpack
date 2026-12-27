# Read from replicas without showing stale data

Fatima changes the name of her event on Seatly, presses Save, and the page shows the old name. She saves again. Same result. Support cannot reproduce it, because five minutes later everything looks right. The save worked the first time. Her next page was read from a copy of the database that had not received the change yet.

## What a replica does

A **replica** is a second database server that keeps copying the changes made on the first one, the **primary**. All writes go to the primary. Reads can go to either.

```text
              writes
+-------+ -----------------> +---------+
| app   |                    | primary |
+-------+ <--+               +---------+
             |                 |     |   copies changes
     reads   |        +--------+     +--------+
             |        v                       v
             |   +-----------+          +-----------+
             +---| replica 1 |          | replica 2 |
                 +-----------+          +-----------+
```

This suits most products, since people read far more than they write. GitHub's main MySQL cluster in 2019 served about 950,000 queries per second, and 900,000 of them went to replicas. OpenAI runs nearly 50 replicas behind one Postgres primary (2026).

A replica also helps when the primary dies, because it can be promoted to take over.

**Replicas do not add write capacity.** Every replica must apply every write too. If the primary is short of write capacity, look for writes you can remove: unused indexes, one-by-one inserts that could be batched, or tables that could move to their own database.

## The copy is a little behind

By default Postgres replication is **asynchronous**: the primary confirms a write to you before the replicas have it. The delay is called **replication lag**. The Postgres manual says it is typically under a second when the replica is fast enough to keep up. During a large import or a slow query on the replica, it can be much more.

You can ask for **synchronous** replication, where the primary waits for a replica to confirm. Then a confirmed write survives the loss of the primary, but each write is slower, and writes stop if no such replica answers. In Postgres the default synchronous setting still does not guarantee that the replica *shows* the change to readers yet. That needs a stricter one, `synchronous_commit = remote_apply`.

## Let users read their own writes

People forgive a list that is a second old. They do not forgive losing the thing they just typed. The guarantee you want is called **read-your-writes**: after a user changes something, that user sees the change.

**The simple way:** after a user writes, send that user's reads to the primary for a fixed time, such as five seconds. Keep the time of the last write in their session. It is a guess, and wrong when lag is longer than that, but it is easy and many teams use it.

**The exact way:** every write has a position in the primary's log. Remember the position of the user's last write, and use a replica only when it has got that far.

```python
replica_position = {"r1": 40, "r2": 42}
last_write = {"fatima": 43}

def can_use(replica, user):
    return replica_position[replica] >= last_write.get(user, 0)

print(can_use("r2", "fatima"))   # False: r2 does not have write 43 yet
print(can_use("r2", "emeka"))    # True: emeka has not written anything

replica_position["r2"] = 43
print(can_use("r2", "fatima"))   # True: it has caught up
```

In Postgres this position is the LSN (log sequence number). `pg_current_wal_lsn()` on the primary gives the current one, and `pg_last_wal_replay_lsn()` on a replica gives how far it has got.

Only the user who wrote needs this. Everyone else keeps using replicas, so the primary stays quiet.

## Decide per screen

Ask of each read: what happens if this is two seconds old?

| Screen | Source |
|---|---|
| Event list, search | replica |
| Event page for visitors | cache, then replica |
| Event page for the organiser who just edited it | primary until the replica catches up |
| "Is this seat free?" while booking | primary |
| Payment status | primary |
| Nightly sales report | replica, perhaps one kept for reports |

Any read that a write depends on belongs on the primary. The check inside "Stop two users buying the same seat" only works there.

## The CAP theorem in one line

You may hear people call databases "CP" or "AP". The useful part is this: when machines cannot reach each other, each one must either **refuse to answer** or **answer and possibly be wrong**. Those are the choices you make per screen. The labels are too rough to describe real databases, as Martin Kleppmann explained in 2015, so describe the behaviour you want instead.

> **Try it:** List five screens of an app you know. For each, write the oldest data that nobody would complain about: 0 seconds, 5 seconds, 10 minutes. You have just written most of a read plan.

## Common mistakes

- **Sending all reads to replicas on day one.** Users stop seeing their own changes.
- **Adding replicas to fix slow writes.** Each one has to do the same writes.
- **Reading from a replica inside a check-then-write.** The decision is made on old data.
- **Not measuring lag.** Alert when it passes the number your design assumes, and stop using a replica that is far behind.

## Remember

- Replicas add read capacity and a spare, not write capacity.
- They are slightly behind by default.
- After a user writes, read from the primary until a replica has that write.
- Choose the allowed staleness per screen. Money and stock are always read from the primary.
