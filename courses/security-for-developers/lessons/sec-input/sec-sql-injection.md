# SQL injection

Kasuwa has a search box for customers. Someone types `' OR 1=1 --` and gets the full customer list. The next visitor is a real customer, Siobhan O'Brien, and for her the page crashes. Both have the same cause: the app glued what they typed into a database command.

## The bug: input becomes part of the command

SQL is the language you use to talk to a database. Here's the search, with the name pasted into the text:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE customers (name TEXT, phone TEXT)")
conn.executemany("INSERT INTO customers VALUES (?, ?)",
                 [("Amina", "0801"), ("Tunde", "0802"), ("O'Brien", "0803")])

def search_bad(name):
    return conn.execute(f"SELECT name FROM customers WHERE name = '{name}'").fetchall()

print(search_bad("Amina"))         # [('Amina',)]
print(search_bad("' OR 1=1 --"))   # [('Amina',), ('Tunde',), ("O'Brien",)]
```

Write out the text the database received and you can see why:

```
SELECT name FROM customers WHERE name = '' OR 1=1 --'
```

The visitor's quote closed the string early. After that, `OR 1=1` is a condition that's always true, and `--` turns the leftover quote into a comment. The database did what it was told. It can't know that part of the command came from a stranger.

A search box is a mild case. The same trick can skip a login, read other tables with `UNION`, or change data. SQL injection is third in the 2026 CWE Top 25, a yearly list of the most dangerous software weaknesses.

## The fix: send the value separately

A **placeholder** (`?`) marks where a value goes. You pass the values beside the SQL, and the database never reads them as commands:

```python
def search(name):
    return conn.execute("SELECT name FROM customers WHERE name = ?", (name,)).fetchall()

print(search("' OR 1=1 --"))  # []
print(search("O'Brien"))      # [("O'Brien",)]
```

One change fixes the attack and Siobhan's crash. The attack text is now only a strange name that nobody has.

Note the comma in `(name,)`. It makes a tuple with one item. Without it Python sends each letter as a separate value and you get an error.

Placeholders look a little different elsewhere: `%s` in most PostgreSQL and MySQL drivers for Python, `$1` in Node's `pg`, `:name` in many others. In Python, `%s` as a placeholder and the `%` operator look alike and are very different:

```
cursor.execute("... WHERE name = %s", (name,))   safe: the driver handles the value
cursor.execute("... WHERE name = %s" % name)     unsafe: Python pastes it first
```

For a partial match, put the wildcard in the value and keep the SQL fixed:

```python
def starts_with(text):
    return conn.execute("SELECT name FROM customers WHERE name LIKE ?", (text + "%",)).fetchall()

print(starts_with("Tu"))  # [('Tunde',)]
```

An **ORM**, a library that writes SQL for you, uses placeholders by default. You're exposed again when you use its raw SQL option and build the string yourself.

## Why removing quotes doesn't work

It's tempting to strip apostrophes from the input. That breaks real names and still leaves holes. A number has no quotes around it, so an attacker needs none:

```python
def by_row_bad(row_id):
    cleaned = row_id.replace("'", "")
    return conn.execute(f"SELECT name FROM customers WHERE rowid = {cleaned}").fetchall()

print(len(by_row_bad("1 OR 1=1")))  # 3
```

Checking input is still good for other reasons, such as rejecting an age of 900. It isn't what stops injection.

## When a placeholder can't help

Placeholders stand in for **values**. They can't stand in for table names, column names or words such as `ASC`. A page with `?sort=phone` needs another way: let the visitor's word **choose** from SQL that you wrote.

```python
ORDER = {"name": "name", "phone": "phone DESC"}

def list_customers(sort):
    if sort not in ORDER:
        raise ValueError("unknown sort order")
    return conn.execute(f"SELECT name FROM customers ORDER BY {ORDER[sort]}").fetchall()

print(list_customers("phone")[0])  # ("O'Brien",)
```

There's an f-string here, and it's safe because only text from `ORDER` can reach it. Leave a comment that says so for the next reader.

## Limit the damage

Add a second layer in case one query slips through:

- Give the app's database account only the rights it uses. A page that shows reports needs to read, so its account shouldn't be able to delete tables.
- Show visitors a plain error. A database error on the page tells an attacker about your tables. Send the details to your log.

## Finding it in review

Search the code for the places where SQL meets string building: `execute(f"`, `execute("..." +`, `.format(` and your ORM's raw methods. For each, ask whether any part of the text can come from outside. "Outside" includes values already in your database, since a user may have typed those last month.

## Common mistakes

- **Trusting internal values.** A username saved safely and later pasted into another query is injected then.
- **Quoting the placeholder.** `'?'` is a string with a question mark in it. Write `?` with no quotes.
- **Building an `IN (...)` list by joining values.** Join question marks, one per value, and pass the values separately.

## Remember

- Injection happens when input becomes part of a command.
- Use placeholders for every value, wherever it came from.
- For column names and sort order, choose from a fixed list.
- Don't clean the input to make it safe. `O'Brien` is a valid name.
