# How systems really get broken into

Amina runs engineering for Kasuwa, a small web app where market traders in Kano, Lagos and Nairobi send invoices and sell stock. She has one free week for security. A colleague wants to spend it on stronger encryption, another on staff training. To choose well, she needs to know how attackers usually get in.

Kasuwa is the example app for this whole course. You'll meet its invoices, reviews, receipt uploads, supplier links and AI helper again.

## Three doors

Verizon studies thousands of real breaches every year. Its 2026 Data Breach Investigations Report (DBIR) lists how attackers first got in, among breaches where that was known:

| Door | Share of breaches | What it looks like |
|---|---|---|
| Unpatched software | 31% | A known flaw in a VPN, server or library that nobody updated |
| Tricked people | 16% | Phishing: a message that gets someone to click, log in or approve |
| Stolen logins | 13% | A password leaked from another site and tried on yours |

Another 6% began with pretexting, which is tricking someone with an invented story, often by phone.

Use this as a rough order of work. Other reports count different cases and get different percentages, so don't add them together or treat them as the odds for your company.

For developers there's a fourth thing to watch: flaws in your own code. Attackers who reach your app look for a missing permission check or an input that turns into a command. Sections 2 and 3 cover those.

## A breach is a chain

Getting in is only the first step. A typical attack on Kasuwa could look like this:

```
1. phishing email        a support agent types a password into a fake page
2. log in as the agent   the password works, no second factor is asked for
3. widen access          the agent's account can open every trader's data
4. find the data         export the customer table
5. take it               copy the file to the attacker's server
```

The attacker needs **every** step to work. You need to break only one, and breaking an early one is cheaper. At step 1 you lose nothing. At step 5 you have customers to inform.

MITRE ATT&CK is a free catalogue of the steps real attackers use. Know that it exists so you can look things up. You don't need to learn it.

## Put a control on more than one step

A **control** is anything that stops or slows an attack, such as a login check, a patch or an alert. Each one fails sometimes, so you want a second one behind it. This is called **defence in depth**.

| Step | A control that can stop it |
|---|---|
| Phishing email | Mail filtering, an easy way to report messages |
| Log in with a stolen password | Passkeys or another phishing-resistant login |
| Widen access | Accounts that can reach only what the job needs |
| Find the data | Permission checks on every request, alerts on large exports |
| Take it | Blocked outbound traffic from servers that don't need it |

You can work out which step a set of controls stops first:

```python
steps = ["phishing email", "stolen login", "widen access", "copy data"]
stopped_by = {
    "phishing email": "mail filter",
    "stolen login": "passkeys",
    "copy data": "outbound filter",
}

active = {"passkeys", "outbound filter"}
for number, step in enumerate(steps, start=1):
    if stopped_by.get(step) in active:
        print(number, step)
        break
# 2 stolen login
```

If the passkey check has a bug, the outbound filter still has a chance at step 4. With one control you'd have none.

Back to Amina's week. Patching the public server and adding a second factor for support staff each close one of the wide doors. Stronger encryption closes none of the three.

## The law, and the rule for this course

> **Note:** Test only systems you own, or systems where the owner has given you written permission that says what you may test and when. Trying an attack on anything else can be a crime in most countries, even if you break nothing and mean well. A friend saying "go ahead" about their employer's site isn't permission, because the site isn't theirs to offer.

Every attack in this course runs against small programs in your own memory. If you want live targets later, use training sites built for it, such as PortSwigger's Web Security Academy. Some companies also publish bug bounty rules, which say exactly what outsiders may test. Stay inside those rules.

If you stumble on a flaw in someone else's system, stop, don't look at more data, and report it privately.

## Common mistakes

- **Buying the interesting control first.** Teams add an expensive tool while a public server waits months for an update. Check the three doors first.
- **Trusting one strong wall.** "It's behind the VPN" fails when the VPN is what gets exploited. Ask what stops the next step.
- **Assuming you're too small.** Much scanning is automatic. Programs try every address on the internet for a known flaw, whoever owns it.

## Remember

- The three common doors are unpatched software, tricked people and stolen logins.
- A breach is a chain. Break it early, and put a second control behind the first.
- When someone suggests a control, ask which step it stops.
- Test only what you own or have written permission to test.
