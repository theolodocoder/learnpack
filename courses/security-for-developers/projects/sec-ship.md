## Goal

Write one script that looks at your own repo and refuses the release if it finds a leaked secret, an unpinned package or an unsafe setting. It runs on your machine and in CI, and takes a few seconds.

## Requirements

- `python gate.py path/to/repo` checks three things: secrets in files, unpinned lines in `requirements.txt`, and unsafe values in one config file.
- It prints one line per problem: file, line if there is one, and what's wrong. It never prints a full secret.
- The exit code is `0` when all is well and `1` when there's any problem. CI reads the exit code to decide whether to stop.
- If a check crashes, the gate fails. A gate that breaks and says "OK" is worse than none.
- It uses only the standard library.
- A README of about ten lines: what it checks, what it can't catch, how to run it.

## Step by step

1. **Reuse your functions** from this section: `find_secrets`, `audit` and `config_problems`.
2. **Read the files.** Use `git ls-files` to get the list, so you skip `.venv`, `node_modules` and anything Git ignores. Skip files that aren't text.
3. **Choose the config format.** JSON is simplest. If your app keeps settings somewhere else, read that instead.
4. **Join them in `main`.** Collect all problems first, then print, then exit. Stopping at the first one makes people run it five times.
5. **Fail closed.** Wrap each check so that an error becomes a problem in the list, with the name of the check.
6. **Test it on a bad repo.** Make a temporary folder with one planted problem of each kind. Build fake keys from pieces, such as `"AKIA" + "IOSFODNN7EXAMPLE"`, or push protection may block your own test file.
7. **Run it in CI.** On GitHub Actions, public repos are free. Add a step that runs `python gate.py .`.

## Check yourself

- Run it on the bad repo. Do you see all three problems, and is the exit code 1? Check with `echo $?` on Mac and Linux, or `echo %errorlevel%` in Windows Command Prompt.
- Run it on a clean repo. Is the exit code 0?
- Make the config file invalid JSON. Does the gate fail and say why?
- Search the output for a full key. There must be none.

## What a real team uses

Your script shows how these tools work. For real coverage, run `gitleaks` for secrets and `pip-audit` for known flaws beside it. They know hundreds of patterns and thousands of advisories. Keep your script for rules that only your project has.

## Stretch goals

- Add an ignore file for false alarms, where each entry must have a reason and an expiry date.
- Scan only the changed files in a pre-commit hook, so it stays fast.
- Call `pip-audit` from the gate and include its findings.
