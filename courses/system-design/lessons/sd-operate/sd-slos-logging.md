# Know when it is broken

On Monday an organiser phones: "People kept giving up at checkout on Saturday." The dashboard shows an average response time of 97 ms and servers at 40% CPU, all green. The problem was real, though. One request in twenty took ten times longer than that, and no chart showed it. The team learned about it from a phone call, two days late.

## Four things to measure

Google's book on running services, known as the SRE book, recommends four signals for anything that serves users:

- **Latency:** how long requests take. Measure failed ones separately, because fast errors make the numbers look good.
- **Traffic:** how many requests arrive.
- **Errors:** how many fail.
- **Saturation:** how full the tightest resource is, such as connections, memory or queue age.

If you can build only one dashboard, build this one.

## Percentiles, because averages hide people

```python
from math import ceil

times = sorted([50] * 95 + [1000] * 5)        # milliseconds
print(sum(times) / len(times))                # 97.5

def percentile(p):
    return times[ceil(p * len(times) / 100) - 1]   # nearest rank, counting from 1

print(percentile(50), percentile(95), percentile(99))   # 50 50 1000
```

The mean is 97.5 ms, and not one request took that long. **p99** shows the truth: some people wait a full second. The 99th percentile means that 99% of requests were at least this fast.

A page that makes 20 calls has a good chance of meeting one slow one, so p99 touches far more than 1% of your users.

You cannot average percentiles from several servers. Combine the raw values, or the histograms, and calculate again.

There are several ways to calculate percentiles. This course uses **nearest rank**, which always gives a real value from the data. Your monitoring tool may show slightly different numbers.

## One target: the SLO

An **SLO** (service level objective) is a promise to yourself, with a number and a time window:

> 99.9% of booking requests succeed over 30 days.

"Succeed" needs a definition. For example: not a 5xx, and answered in under 2 seconds. "Seat taken" is a correct answer, so it counts as success.

The rest, 0.1%, is your **error budget**: how much failure you accept.

```python
total, failed, slo = 1_000_000, 400, 0.999
allowed = (1 - slo) * total
print(round(allowed), round(allowed - failed))        # 1000 600
print(round((failed / total) / (1 - slo), 2))         # 0.4
```

600 more bookings may fail this month. The last number is the **burn rate**: 1.0 uses up exactly the whole budget by the end of the window, and 10 uses it up in three days.

The budget settles an old argument. While there is plenty left, ship. When it is spent, reliability work goes first and risky changes wait. Nobody has to win a debate.

Do not aim for 100%. Each extra nine costs more, and the user's phone network fails more often than that anyway. As a scale, 99.9% over 30 days allows about 43 minutes of complete downtime, and 99.99% about 4.

Begin with one SLO, for the action that matters most. Set it near what you achieve today, and raise it when users need more.

## Wake people for symptoms

An alert that wakes someone should mean that **users are being hurt now, and a person must act**.

| Signal | Do what |
|---|---|
| Booking errors use up the budget 10 times too fast | wake someone |
| The oldest ticket email has waited 30 minutes | wake someone, or tell them in the morning |
| CPU is at 90%, and users are fine | look at it in working hours |
| Disk will be full in 10 days | open a ticket |

High CPU is a possible cause. It may never hurt anybody. If you wake people for causes, they learn to ignore alerts, and then they ignore the real one. A resource that will certainly run out in an hour is the exception.

## One rich log line per request

When the alert fires, you need to know who is affected and what they have in common. Ten scattered messages per request are hard to search. Write **one line at the end of each request with everything in it**, as JSON. Stripe calls these canonical log lines and, in 2019, described using them in almost every service.

```python
import json

print(json.dumps({
    "request_id": "r-8f2c", "path": "/bookings", "status": 503, "ms": 2041,
    "user_id": 7, "event_id": 42, "db_ms": 12, "payment_ms": 2003, "retries": 2, "version": "a91f"}))
```

From this one line you can see that the payment provider was slow, and not your database. Group the lines by `version` to see whether the last deployment caused it.

Create the **request id** at the edge, pass it in a header to every service you call and into every job, and show it on the error page. A support message with that id leads straight to the line.

Never log passwords, tokens or card numbers. Log ids and not names or email addresses, because many people can read logs and logs are kept for a long time.

> **Try it:** Write an SLO for an app you have worked on, in one sentence with a number and a window. Then list the log fields you would need to calculate it.

## Common mistakes

- **Watching the average.** It can look fine while 5% of users give up.
- **Counting "seat taken" as an error.** Your numbers then get worse when sales are good.
- **An SLO that nobody uses.** If spending the budget changes nothing, it is decoration.
- **Alerting on everything.** Ten alerts a night teach people to sleep through them.

## Remember

- Latency, traffic, errors, saturation.
- Use p50, p95 and p99, never only the mean.
- One SLO on the most important action. The remainder is a budget you may spend.
- Wake people for harm to users. Look into causes in the daytime.
- One log line per request, with a request id.
