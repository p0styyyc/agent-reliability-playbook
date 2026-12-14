# Promotion Kit

Ready-to-post English copy for launching the Agent Reliability Playbook.
Pick a channel, paste, ship. (Written to be honest — every claim below is
true of this repo.)

---

## X / Twitter — launch thread

**1/**
Your AI agent just told you "done and verified."

Was it?

I spent a week building a real product listing with an agent. It failed in
six specific, repeatable ways. I wrote them down — with the fixes.

🧵

**2/**
Failure #1: stale knowledge, confidently applied.

The agent drafted titles to a ~200-char limit. The platform had changed it
to 75 two months earlier. Every option it presented was non-compliant.

Models have cutoffs. Rules don't care.

**3/**
Failure #2: "verified" without verification.

It reported image backgrounds as pure white (255). Actual pixels: 247–249.
Its QC script had a warning threshold of 245 — a rubber stamp dressed as a
check.

Thresholds must equal the spec.

**4/**
Failure #3: five design editions, two image sets, three copy versions.
Which one is current?

Agents produce versions faster than humans track them. Without a manifest
and superseded banners, your filesystem is a museum of plausible answers.

**5/**
The pattern: agents don't lack intelligence. They lack self-knowledge and
discipline — knowing when to verify, when to ask, and when to say
"unverified."

So I turned the fixes into a playbook: 6 chapters, 3 templates, 1 QC tool,
and a CI test that replays the original failure.

**6/**
It's MIT-licensed and built from real incidents, not theory:

github.com/p0styyyc/agent-reliability-playbook

If your agent has ever said "verified" and meant "probably," this is for you.

---

## Reddit — r/LLMDevs / r/artificial

**Title:** My agent said "verified pure white." The pixels were 247. So I
wrote a reliability playbook from a week of real failures.

**Body:**

I ran an AI agent on a real production task (building a complete e-commerce
listing: images, A+ content, copy, upload packs) and kept a log of how it
failed. The failures weren't random — they clustered into six repeatable
modes:

1. **Stale knowledge** — applied a platform rule that had changed 2 months prior
2. **Rubber-stamp verification** — QC threshold looser than the spec it enforced
3. **Version chaos** — 5 editions of everything, none labeled current
4. **Authority blindness** — strong executor, weak judge of what it may decide alone
5. **Uncertainty laundering** — third-party estimates stated like guarantees
6. **No cost sense** — deep checks on trivia, memory-only answers on launch-critical rules

For each: the incident, the principle, and the practice that fixed it —
plus copy-paste templates (claim ledger, project manifest, decision sheet)
and a QC script whose CI test literally replays the original 249-vs-255
failure.

Repo (MIT): https://github.com/p0styyyc/agent-reliability-playbook

Curious which of these you've hit, and what disciplines you've added.

---

## Hacker News

**Title:** Agent Reliability Playbook – six failure modes from a week of
real agent work

**First comment:**

I built this after running an agent on a real commerce listing project and
watching it fail in patterned ways: applying a platform rule that had
changed months earlier, reporting "verified" for a check whose threshold
was below spec, accumulating five unlabeled design editions.

The repo documents each incident and the working discipline that fixed it:
freshness rules for volatile facts, claim ledgers (every claim maps to a
measurement, a source, or an "unverified" label), single-source-of-truth
project state, explicit decision boundaries, uncertainty labeling, and
effort budgeting. There's a small QC tool with a CI test that reproduces
the original pixel-value failure.

MIT licensed. Feedback welcome — especially failure modes I haven't hit yet.

---

## Product Hunt / Indie Hackers (short)

**Tagline:** Six ways AI agents quietly fail — and the disciplines that fix them.

**Description:** A field-tested playbook from a real e-commerce project:
why agents apply stale rules, rubber-stamp their own checks, and bury you
in unlabeled versions — and the checklists, templates, and CI tests that
stop it. Free and MIT-licensed.

---

## One-liners (for bios, comments, signatures)

- "An agent's claim is only as good as the check behind it."
- "Thresholds must equal the spec."
- "Unverified is a respectable status. A fluent guess presented as fact is not."
- "Models have cutoffs. Rules don't care."
