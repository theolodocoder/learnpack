# Threat model a feature in 15 minutes

Tunde is about to build "Upload a receipt" for Kasuwa. The happy path is easy: pick a photo, save it, show it on the invoice. Two weeks after launch someone uploads a web page instead of a photo, and someone else opens other traders' receipts by changing a number. Both problems were visible in the design. Fifteen minutes with a pen would have found them.

That exercise is called **threat modelling**: thinking through what could go wrong before you write the code.

## Four questions

The method most teams use comes down to four questions, listed in OWASP's Threat Modeling Cheat Sheet:

1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Did we do a good enough job?

A few lines for each is plenty for one feature.

## 1. What are we working on? Draw it

Use boxes for the parts, arrows for data that moves, and a dashed line wherever data goes from a less trusted place to a more trusted one. That line is a **trust boundary**.

```
            trust boundary               trust boundary
                  |                            |
[Browser] --photo-+--> [Kasuwa app] --file-----+--> [File storage]
                  |         |
                  |         +--invoice row--------> [Database]
```

You control the app. You control nothing in the browser: a visitor can change the page, skip your JavaScript and send any request they like. So every arrow that starts in the browser carries untrusted data.

## 2. What can go wrong? Ask at each crossing

Most problems sit where an arrow crosses a boundary. Ask the same four things there:

| Question | For the receipt upload |
|---|---|
| Who are you? | Can someone upload without logging in? |
| Are you allowed? | Can Tunde attach a file to Amina's invoice, or open hers? |
| Is this input valid? | What if it's 5 GB, or a web page called `photo.png`? |
| Would we notice abuse? | Would anyone see 10,000 uploads in an hour? |

If you get stuck, use **STRIDE** as a list of prompts: spoofing (pretending to be someone), tampering, repudiation (denying you did it), information disclosure, denial of service, and elevation of privilege (getting more rights). It's there to jog your memory. You don't have to fill in every letter for every box.

Once the diagram is data, a program can point at the weak arrows:

```python
trust = {"browser": 0, "app": 5, "storage": 7}
arrows = [
    ("upload photo", "browser", "app", {"login check"}),
    ("save file", "app", "storage", {"login check", "input check"}),
    ("show photo", "app", "browser", set()),
]

for name, start, end, checks in arrows:
    goes_up = trust[end] > trust[start]
    missing = {"login check", "input check"} - checks
    if goes_up and missing:
        print(name, "is missing:", sorted(missing))
# upload photo is missing: ['input check']
```

`show photo` isn't flagged because it goes from high trust to low. It can still leak data, which is why "are you allowed?" is on the list too.

## 3. What are we going to do? Decide

Each threat gets one of four decisions, written down with a name beside it:

| Decision | Example |
|---|---|
| Fix it | Check that the invoice belongs to the person uploading |
| Remove the feature | Drop "upload by URL" from the first version |
| Hand it over | Use a storage service that scans files for malware |
| Accept it | "A trader can upload a blurry photo. We accept that. Amina, 12 Jan" |

Accepting a risk is a normal choice when it's written down and the right person agreed. A risk that nobody mentioned hasn't been accepted by anyone.

## 4. Did we do a good enough job?

Before you ship, check three things. Does the diagram still match what you built? Did every "fix it" get done, with a test? Did the feature gain an arrow nobody looked at?

Redo the exercise when the design changes: a new input, a new outside service, a new kind of user. A change of button colour doesn't need one.

## What one page looks like

```
Feature: receipt upload           Date: 12 Jan      By: Tunde, Amina
Diagram: (photo of whiteboard)
Threats
 1. Open someone else's receipt   Fix: owner check + test as wrong user
 2. Huge file fills the disk      Fix: 10 MB limit
 3. HTML file runs in our site    Fix: allow png/jpg only, serve as download
 4. Upload by URL reaches inside  Remove: not in version 1
 5. Blurry photo                  Accept: Amina
First to build: 1
```

> **Try it:** pick the last feature you shipped. Draw it in five minutes and mark each arrow that starts in a browser, a phone or another company's system. Check that each has an answer to "are you allowed?".

## Common mistakes

- **Counting the browser as a control.** Hiding the admin button or checking the file type in JavaScript helps honest users. An attacker sends the request directly, so the server must check again.
- **Trying to list everything.** Forty threats with no decisions help nobody. Five with decisions change what you build.
- **Leaving it to a specialist.** The person building the feature knows its odd corners. A security colleague is a good second pair of eyes.

## Remember

- Ask the four questions: what are we building, what can go wrong, what will we do, did it work?
- Look hardest where data crosses from less trusted to more trusted.
- At each crossing: who are you, are you allowed, is it valid, would we notice?
- Every threat ends with a decision and a name.
