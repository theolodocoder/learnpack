# Keep secrets out and check every new package

An agent is wiring Chairtime to a text-message service. To get past an error, it pastes the API key straight into `messages.py` and adds a package called `easy-sms-helpers`. The code runs. You're one `git push` away from publishing a live key, and one `pip install` away from running code from a stranger.

## Keep secrets out of the repo

A **secret** is anything that gives access: an API key, a password, a database address with a password in it. Code should read it from the environment and fail clearly when it's missing:

```python
import os

def sms_key():
    key = os.environ.get("SMS_API_KEY")
    if not key:
        raise RuntimeError("Set SMS_API_KEY. See the README.")
    return key

try:
    sms_key()
except RuntimeError as error:
    print(error)
# Set SMS_API_KEY. See the README.
```

Four habits cover most of the risk:

- **Give the agent a fake or limited key.** Use the service's test mode, with a low spending limit and a short life if it offers them. Never production.
- **List `.env` in `.gitignore`** before you create the file, along with copies such as `.env.local`. Better, keep real keys outside the project folder.
- **Deny the agent's tools access to those files.** The table in "Set up so mistakes are cheap" shows where.
- **Don't paste keys into the chat, and don't log them.**

People leak keys as well. A 2026 study of 4,022 agent-written pull requests found that humans had added 67.6% of the genuine leaked secrets in them, and that review and scanners had missed 81.1% before merging. It covers one dataset of public repositories, so treat the numbers as a warning and not a rate for your team.

## Scan before you push

Look at what you're about to send:

```bash
git diff origin/main...
```

Then let a tool look too. Scanners search for the shapes of known keys. In the exercise you'll write a small one that knows three patterns. Real projects use a maintained scanner such as Gitleaks, plus **push protection** on GitHub, which blocks a push when it recognises a secret. Neither one recognises every secret.

## If a secret gets out

Removing the line in a new commit isn't enough. The old commit still has it, and anyone who fetched the repo has a copy. In this order:

1. **Revoke the key** at the service that issued it. This is the step that ends the danger.
2. Create a new one and store it properly.
3. Check the service's logs for use you don't recognise.
4. Tell your team. Then clean the Git history if you still want to.

Do step 1 within minutes, even if the repo is private.

## Packages that don't exist

Models sometimes invent package names. Researchers at USENIX Security 2025 tested 16 models and found that at least 5.2% of the packages suggested by commercial models, and 21.7% by open ones, didn't exist. A 2026 rerun on five newer models found between 4.62% and 6.10%. That one hasn't been peer-reviewed.

The worry is that somebody registers an invented name and fills it with malware. The 2026 study found 53 such names that several models shared and that were still free to register. It found **no evidence** that anyone had used them in an attack. Lookalike names, such as `reqeusts`, are an older version of the same trick.

## Four questions before you install

Installing a package can run its code on your machine, with your access. For every new name in the diff, ask:

1. **Is it the official name?** Find it in the project's own documentation, not in the chat.
2. **Who publishes it?** Look for a link to a real repository with real history.
3. **How old is it, and who uses it?** A package from last week with no users needs a very good reason.
4. **Do we need it?** Ten lines of your own code may be easier to look after.

"It exists on PyPI" answers none of these. An attacker's package exists too.

A list of approved packages makes the check quick:

```python
import difflib

approved = ["requests", "flask", "sqlalchemy"]
for name in ["flask", "reqeusts", "easy-sms-helpers"]:
    if name not in approved:
        print(name, "-> did you mean", difflib.get_close_matches(name, approved, n=1), "?")
# reqeusts -> did you mean ['requests'] ?
# easy-sms-helpers -> did you mean [] ?
```

Then tell the agent the rule: "Don't add packages. If you think we need one, stop and say why." A lockfile, which records exact versions, also makes any new package show up in the diff.

## Common mistakes

- **Deleting the key and moving on.** If it was pushed, revoke it.
- **Trusting a clean scan.** It means that no known pattern matched.
- **Letting an agent fix a failed install by trying other names.** Each guess runs somebody's code.

## Remember

- Code reads secrets from the environment. The agent gets a limited key.
- Read your diff and scan it before every push.
- A pushed secret is a leaked secret: revoke first, clean up later.
- Look up every new package before you install it.
