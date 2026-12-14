# 01 — Freshness: knowledge expires, agents don't notice

## The incident

An agent drafted Amazon listing titles against a "~200 character" title limit
from its training knowledge. Amazon had changed the rule on 27 July 2026:
non-media titles must be ≤75 characters, with a separate 125-character
"Item Highlights" field. All three title options the agent presented for a
human decision were non-compliant. The decision itself was void.

The agent wasn't wrong about the old rule. It was wrong about *when* it was.

## The principle

Model knowledge has a cutoff; the world doesn't. Any fact that can change —
platform rules, prices, policies, deadlines, API behavior, regulations — must
be treated as **expired until re-verified**, no matter how confident the
memory feels.

## The practice

1. **Classify every fact you rely on:**
   - *Stable* (physics, math, history, language) — memory is fine.
   - *Volatile* (rules, prices, policies, schedules, availability) — verify live.
   - *Unknown* — assume volatile.
2. **Verify volatile facts at the authoritative source**, not a summary of it.
   Platform rule → the platform's own announcement/help page. Price → the
   merchant's live page. Deadline → the organizer's published schedule.
3. **Record the verification**: source URL, date checked, and the exact value
   used. If you can't produce the source, you didn't verify.
4. **When a rule turns out to have changed**, don't just fix the output —
   fix every artifact that encoded the old rule (templates, checklists,
   scripts), and say plainly that the earlier work was wrong.
5. **Date your knowledge in deliverables.** "Checked 2026-12-11 against
   Seller Central UK announcement of 10 Jun 2026" ages gracefully; an undated
   claim rots silently.

## Red flags that a fact needs re-verification

- It involves a number someone could have changed (limits, fees, dates).
- Your memory of it feels *fluent* — fluency is not evidence of currency.
- Acting on it wrongly is expensive or hard to reverse.
- The source you'd cite is "I recall" rather than a document.
