# Files, commands and unsafe loading

Traders download receipts from `/receipts?name=march.pdf`. Someone asks for `/receipts?name=../config.txt` and Kasuwa politely sends its settings file, with the database password in it. The code did what it said: open the uploads folder, add the name, send the file.

This lesson covers three places where input reaches the server itself: file paths, shell commands and saved data.

## File paths: resolve, then check

`..` means "one folder up". Joining a name to a folder doesn't keep it in that folder. This attack is called **path traversal**:

```python
from pathlib import PurePosixPath

print(PurePosixPath("/srv/uploads") / "../config.txt")  # /srv/uploads/../config.txt
print(PurePosixPath("/srv/uploads") / "/etc/passwd")    # /etc/passwd
```

The second line surprises people. If the name is an absolute path, Python drops the folder completely.

Removing `../` from the name doesn't fix it. `....//` turns into `../` after one removal, and there are other spellings. Work out where the path really ends, then ask whether that's inside the folder:

```python
from pathlib import Path

def inside(base, name):
    base = Path(base).resolve()
    full = (base / name).resolve()
    return base in full.parents

print(inside("/srv/uploads", "march.pdf"))         # True
print(inside("/srv/uploads", "../config.txt"))     # False
print(inside("/srv/uploads", "/etc/passwd"))       # False
print(inside("/srv/uploads", "../uploads-old/a"))  # False
```

`resolve()` removes the `..` parts and follows symbolic links, which are shortcuts to other files. The last line is why you compare whole folders. As plain text, `/srv/uploads-old/a` starts with `/srv/uploads`:

```python
print("/srv/uploads-old/a".startswith("/srv/uploads"))  # True
```

> **Note:** the PortSwigger video says to check that the final path "starts with" the base folder. That works only if you compare up to a folder separator, or by folder as above.

A better design avoids the question. Store each upload under a random ID you made, keep the original name in the database, and look the file up by ID. Then no file path ever comes from the visitor. Remember the ownership check from *Access control* as well: a safe path can still be someone else's receipt.

## Commands: send a list, never a sentence

Kasuwa makes small pictures by running a tool called `convert`. If you build one string and hand it to a shell (the program that reads command lines), the shell looks for special characters in it. `;` ends one command and starts the next:

```python
filename = "goat.png; echo hacked"
print(f"convert {filename} small.png")
# convert goat.png; echo hacked small.png
```

That's two commands, and the second was written by a stranger. This is **command injection**. It was the most common weakness among flaws added to CISA's catalogue of known exploited vulnerabilities in the past year (counted in December 2026).

Pass a list. Each item reaches the program as one argument and no shell reads it:

```
subprocess.run(["convert", filename, "small.png"], check=True)   safe from ;
subprocess.run(f"convert {filename} small.png", shell=True)      unsafe
```

One trap remains. A name that starts with `-` can be read as an **option**: a file called `-delete` might tell the tool to do something else. Check the name against what you accept:

```python
import re

NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\.png")

print(bool(NAME.fullmatch("goat.png")))    # True
print(bool(NAME.fullmatch("-x.png")))      # False
print(bool(NAME.fullmatch("goat.png\n")))  # False
```

Use `fullmatch`. A pattern that ends in `$` also accepts a newline at the end:

```python
print(bool(re.match(r"[a-z]+\.png$", "goat.png\n")))  # True
```

Better still, skip the command. A library such as Pillow makes thumbnails with no shell at all. Keep any image tool up to date, because it reads files from strangers.

## Loading: some formats are programs

`pickle` is Python's way of saving any object. Loading a pickle can run code chosen by whoever made it. Python's own documentation says to unpickle only data you trust. `eval` and `exec` run text as Python directly.

| Never use on untrusted data | Use instead |
|---|---|
| `pickle.loads` | `json.loads` |
| `eval`, `exec` | `json.loads`, or `ast.literal_eval` for small trusted-size values |
| `yaml.load` with an unsafe loader | `yaml.safe_load` |

Machine learning models are often shipped as pickles, so a model file from a stranger is a program from a stranger. Prefer formats that hold only data, such as safetensors.

JSON can't run code, but it can still have the wrong shape. Check it before you use it:

```python
import json

def read_order(text):
    data = json.loads(text)
    if not isinstance(data, dict) or type(data.get("qty")) is not int or not 1 <= data["qty"] <= 100:
        raise ValueError("bad order")
    return data["qty"]

print(read_order('{"qty": 3}'))  # 3
```

`type(...) is int` is deliberate: in Python `True` counts as an `int`, and you don't want an order for `True` bags.

## Say what you accept

Every fix here states what's **allowed**: inside this folder, a name in this pattern, a number from 1 to 100. A list of forbidden things is never complete, and an attacker needs only the one you forgot.

## Common mistakes

- **Checking the path before resolving it.** Resolve first, then compare.
- **Using `shell=True` for convenience.** It's handy for your own fixed commands and dangerous once any part comes from outside.
- **Trusting the file extension.** `photo.png` can hold anything. Limit size, check the type with a library, and serve uploads from a separate domain or as downloads.

## Remember

- Resolve the full path, then check that the folder is one of its parents.
- Give commands a list of arguments and check names that could look like options.
- Load untrusted data as JSON, and check its shape.
- List what you accept, not what you block.
