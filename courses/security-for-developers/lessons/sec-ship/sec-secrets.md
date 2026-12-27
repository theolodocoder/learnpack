# Keep secrets out of code

Daniel is fixing Kasuwa's SMS feature late on a Friday. To test quickly he pastes the provider's key into the file, then commits and pushes. Two minutes later he notices, deletes the line and pushes again. On Monday the SMS bill is enormous. The deleted line was still in the history, and a program that watches public commits had found it almost at once.

A **secret** is any value that gives access by itself: API keys, database passwords, signing keys, access tokens. GitGuardian, which sells secret scanning, counted 28.6 million new secrets in public GitHub commits in 2025, up 34% on the year before.

## Where secrets belong

| Place | Good for |
|---|---|
| Environment variables, set by your host or CI | Most small and medium apps |
| A secrets manager (from your cloud provider, Vault, 1Password) | Teams, many services, automatic rotation, a record of who read what |
| A `.env` file on your own machine, listed in `.gitignore` | Local development, with test keys only |

And where they don't:

- Source code, including tests, notebooks and example files
- Chat, tickets, screenshots and wiki pages
- Frontend code. Anything sent to a browser is public, whatever the variable is called
- AI tool config and prompts. Assistants read project files and may send them to a service. Check what yours can read

Read the value in one place, at startup, and stop if it's missing:

```python
env = {"SMS_KEY": "", "DB_URL": "sqlite://"}  # a real app uses os.environ

def need(name):
    value = env.get(name, "").strip()
    if not value:
        raise RuntimeError(f"missing setting: {name}")
    return value

print(need("DB_URL"))  # sqlite://
try:
    need("SMS_KEY")
except RuntimeError as error:
    print(error)       # missing setting: SMS_KEY
```

The error names the setting and never prints its value. Error messages travel to logs and monitoring tools that many people can read.

Commit a file called `.env.example` with the names and empty values. New teammates see what they need, and nothing leaks.

## When one leaks: revoke first

Git keeps every version of every file. Deleting the line adds a new version and leaves the old one where it was. Making the repo private doesn't help either, since copies may already exist.

Do this, in this order:

1. **Revoke or rotate the key** at the provider. Rotating means making a new one and switching off the old one. Now the leaked value is worthless.
2. **Put the new key** where it belongs and redeploy.
3. **Check for use.** Look at the provider's log from the moment of the leak. Any use you can't explain makes this an incident. See *The first hour of an incident*.
4. **Tell your team**, even if nothing seems to have happened.
5. **Clean up the history if you still need to.** GitHub's own guide says that after revoking, rewriting history is usually unnecessary. It breaks everyone's copies.

People often start with step 5 because it feels like hiding the mistake. During that hour the key still works.

> **Note:** if switching off the key will stop a live service, make the new key first, deploy it, then revoke the old one. Do it in minutes. If you can see the key being misused, revoke at once and accept the outage.

## Catch it before it leaves your machine

- **Push protection** on GitHub refuses a push that contains a known kind of key. Check that it's on for your repos.
- **A scanner before each commit.** `gitleaks` is free and can run as a pre-commit hook, a script Git runs before it makes a commit. Run it in CI too, because hooks can be skipped.

Scanners work because many providers give keys a fixed start. That makes them easy to spot:

```python
import re

line = "key = '" + "AKIA" + "IOSFODNN7EXAMPLE" + "'"  # Amazon's documented fake key
match = re.search(r"\bAKIA[A-Z0-9]{16}\b", line)
print(match.group()[:4] + "...")  # AKIA...
```

Print only a masked preview. A scanner that logs the full secret has leaked it again.

They miss things. A database password such as `mango2026` has no pattern. So a clean scan is helpful, and a code reviewer should still look.

## Make each key worth less

Assume one will leak someday, and choose keys that limit the harm:

- **Small scope.** The SMS key can send messages. It can't read billing.
- **One key per use.** Separate keys for Daniel's laptop, for CI and for production. You can then revoke one without stopping the others, and the log shows which one leaked.
- **An expiry date.** A key that dies in 90 days can't surprise you in three years.
- **No key at all.** Many clouds and CI systems can give a job a short-lived token when it runs (GitHub Actions does this with OIDC). There's nothing stored to steal.

## Common mistakes

- **Trusting a private repo.** Every member, laptop, CI job and connected app can read it. One day it may be made public.
- **Rotating without checking use.** The new key is safe, and you still don't know what the old one was used for.
- **Printing the environment to debug.** `print(os.environ)` in a CI job writes every secret to a log.

## Remember

- Secrets live in the environment or a secrets manager. Code only knows their names.
- A leaked key gets revoked first. Cleaning the history comes last, if at all.
- Turn on push protection and run a scanner before commits and in CI.
- Small scope, one key per use, short life.
