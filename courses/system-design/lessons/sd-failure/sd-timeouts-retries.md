# Time out, then retry carefully

Seatly's payment provider slows from 200 ms to 60 seconds. Nobody set a timeout, so every checkout request waits, holding a server thread and a database connection. Within two minutes nothing on Seatly works, including pages that have nothing to do with payments. When the provider comes back, thousands of clients retry at the same instant and knock it over again. The first problem is a missing timeout. The second is a careless retry.

## Put a timeout on every remote call

A **timeout** is how long you wait before giving up. Many libraries have none by default, or a very long one. Python's popular `requests` library waits for ever unless you pass `timeout=`.

How long? Look at how the service normally behaves. Amazon's guide (2019) suggests starting from a slow percentile: if you accept that 0.1% of good calls will be cut off by mistake, use the service's p99.9 latency, the time that 99.9% of calls stay under. If p99.9 is 800 ms, a timeout of about 1 second is reasonable.

Also set a **deadline** for the whole request. If a user waits at most 10 seconds, three tries of 5 seconds each do not fit. Before each try, check how much time is left.

## Retry only when all three are true

1. **The failure is temporary.** A timeout, a dropped connection, 503, or 429 when it tells you to wait. A 400 or "card declined" will fail again.
2. **Repeating is safe.** Reading twice is harmless. Charging twice is not. "Make repeats harmless" shows how to make writes safe to repeat.
3. **You stop soon.** Two or three tries in total is typical when a user is waiting.

Amazon calls retries "selfish": each one takes more of a struggling server's time to improve your own chance.

## Back off, with a cap and jitter

Retrying immediately hits a service that is already in trouble. **Exponential backoff** doubles the wait each time, up to a **cap**. **Jitter** makes the wait random, so that clients that failed together do not come back together.

```python
import random

rng = random.Random(4)           # a fixed seed, so this example repeats
base, cap = 0.2, 5.0             # seconds

for n in range(6):
    limit = min(cap, base * 2**n)
    print(f"retry {n + 1}: wait {rng.uniform(0, limit):.2f} s (limit {limit:.1f})")
# retry 1: wait 0.05 s (limit 0.2)
# retry 2: wait 0.04 s (limit 0.4)
# retry 3: wait 0.32 s (limit 0.8)
# retry 4: wait 0.25 s (limit 1.6)
# retry 5: wait 0.21 s (limit 3.2)
# retry 6: wait 2.01 s (limit 5.0)
```

Choosing anywhere from 0 to the limit is called **full jitter**. AWS compared approaches in 2015 and found that jitter greatly reduces the wasted work compared with backoff alone. When a server sends a `Retry-After` header, wait at least that long.

## Retry at one layer

Suppose a request passes through five layers, and each one tries three times. When the bottom one fails, the tries multiply:

```python
print(3 ** 5)   # 243 calls to the database for one click
```

Choose one layer to retry, usually the one that talks directly to the failing service, and let the others pass the error up.

Check your libraries too. Many SDKs (the client packages that companies publish for their APIs) already retry. If the SDK makes one call plus two retries and you wrap it in a loop of three tries, one request can become nine calls. Turn one of them off.

## Limit retries overall

Three tries per request sounds modest. When everything is failing, it is still three times the normal traffic, at the worst moment.

A **retry budget** is a shared limit for the whole process, such as 60 retries a minute (the example in Google's SRE book). While failures are rare you never notice it. In an outage it runs out at once, and new requests fail quickly without retrying.

```text
request fails --> budget left? -- yes --> back off, retry
                              \-- no ---> return the error now
```

A **circuit breaker** is another way to do this. After many failures it "opens" and refuses all calls for a while, then lets a few through to test. Good teams disagree about it. Shopify recommends it and built one (2022). Amazon's guide says breakers add a second mode of behaviour that is hard to test, and prefers a budget. Either one is much better than unlimited retries. The exercise uses a budget because it has fewer moving parts.

## Decide what the user sees

After the last try, something must still happen. An event page can load without its "similar shows" box. A checkout can say "We are confirming your payment" and finish in the background. Decide this for each dependency in advance.

## Common mistakes

- **Retrying every exception.** Bugs and bad requests fail the same way each time.
- **Backoff without jitter.** The waits grow, but the clients still arrive together.
- **Retries in the SDK, in your code and in the job runner.** Count the product, not the sum.
- **Treating a timeout as "it did not happen".** The work may have finished, and only the answer was lost.

## Remember

- Every remote call gets a timeout, and the whole request gets a deadline.
- Retry temporary failures, only when repeating is safe, and only a few times.
- Wait a random time between 0 and `min(cap, base × 2^n)`.
- Retry at one layer, with a shared budget.
