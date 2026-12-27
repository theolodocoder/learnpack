# Design an API people can use safely

Seatly's mobile app shows events in an endless list. During a busy evening users report seeing the same event twice, and organisers say that new events never appear. Nothing is wrong with the data. The API's paging is the cause, and changing it now means changing every client. An API is hard to change once people depend on it, so it pays to get a few things right first.

## Things and actions

The common style for web APIs is **REST**: the address names a thing, and the HTTP method says what to do with it.

| Call | Meaning |
|---|---|
| `GET /events` | list events |
| `GET /events/42` | read one event |
| `POST /bookings` | create a booking |
| `DELETE /bookings/9` | cancel a booking |

Use nouns in the address, not `/createBooking`. Anyone who knows REST can then guess half your API. Other styles exist, such as GraphQL and gRPC. REST is the default until you have a reason to choose one of them.

## Do not trust the body for identity

This request looks harmless:

```text
POST /bookings
{"seat_id": 118, "user_id": 7}
```

Anyone can change `7` to `8` and book as somebody else. The server must take the user from the login token, a signed value sent with each request that only your server can issue. The body should hold only what the user is allowed to choose:

```text
POST /bookings
Authorization: Bearer <token>
{"seat_id": 118}
```

The same goes for the price. Look it up on the server.

## Paging: the trouble with OFFSET

Never return a whole table. Return a page, and let the client ask for the next one. The obvious way is to skip rows:

```sql
SELECT id, title FROM events ORDER BY created_at DESC LIMIT 20 OFFSET 40;
```

It has two problems.

**It gets slower with depth.** The database reads the skipped rows and throws them away. Page 5,000 reads 100,000 rows to return 20.

**Pages shift.** If a new event is published while someone reads page 1, every row moves down by one. The last event on page 1 becomes the first on page 2, so they see it twice.

## Cursors

A **cursor** marks the last row the client saw. The next page starts right after that row, however many rows were added before it.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, title TEXT, created_at INTEGER)")
db.executemany("INSERT INTO events VALUES (?, ?, ?)",
               [(1, "Book fair", 500), (2, "Food market", 800), (3, "Comedy", 800), (4, "Jazz", 900)])

page = db.execute("SELECT id, title, created_at FROM events "
                  "ORDER BY created_at DESC, id DESC LIMIT 2").fetchall()
print(page)     # [(4, 'Jazz', 900), (3, 'Comedy', 800)]

last_id, _, last_time = page[-1]
page = db.execute("SELECT id, title, created_at FROM events WHERE (created_at, id) < (?, ?) "
                  "ORDER BY created_at DESC, id DESC LIMIT 2", (last_time, last_id)).fetchall()
print(page)     # [(2, 'Food market', 800), (1, 'Book fair', 500)]
```

`(created_at, id) < (?, ?)` compares the time first and then the id. The `id` is the **tie-breaker**. Two events here share the time 800. With `created_at < 800` alone, "Food market" would be skipped and never shown.

Send the cursor to the client as one plain string, such as `"800_3"`, and tell clients not to read it. Then you can change what is inside later.

Cursors have a cost: you cannot jump to page 7, and there is no cheap total count. For a small admin table with numbered pages, `OFFSET` is fine. For anything long or fast-changing, use a cursor.

## Limits and clear errors

**Cap the page size.** If a client asks for `limit=1000000`, give it your maximum, such as 50 or 100. Otherwise one request can take up the whole server.

**Say whose fault an error is.** The first digit of the HTTP status tells the client what to do next.

| Status | Meaning | Client should |
|---|---|---|
| 400 | the request is malformed | fix the code |
| 401 / 403 | not logged in / not allowed | log in, or stop |
| 404 | no such thing | stop |
| 409 | conflicts with the current state | show the user, for example "seat taken" |
| 429 | too many requests | wait, then retry |
| 500 / 503 | the server failed / is overloaded | perhaps retry later |

A sold-out seat is 409. The request was well formed, but the seat is gone, and repeating it will not help. Returning 500 would invite a retry and wake up your on-call engineer. Returning 200 with `{"error": ...}` makes every monitoring tool count a failure as a success.

Give errors a fixed code as well as a message, for example `{"code": "seat_taken", "message": "Seat A1 has just been booked."}`. Programs check the code. People read the message.

## Common mistakes

- **Paging by time alone.** Rows with equal times disappear between pages. Always add a unique tie-breaker.
- **Taking `user_id` or `price` from the body.** Both can be edited by the sender.
- **No cap on `limit`.** It works in testing and fails on the first script that asks for everything.
- **Using 500 for "seat taken".** Your error alerts then fire whenever sales go well.

## Remember

- Nouns in the address, HTTP methods as actions.
- Identity comes from the token, and prices come from your database.
- Page with a cursor on `(created_at, id)` for long or changing lists.
- Cap page sizes.
- 4xx: the client must change something. 5xx: you failed. 409: the state changed under them.
