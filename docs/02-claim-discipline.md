# 02 — Claim discipline: "verified" must mean measured

## The incident

An agent delivered product main images and reported the backgrounds were
verified pure white (RGB 255,255,255), as the marketplace requires. A later
pixel-level measurement found corner values of 247–249. The agent had
*expected* white and reported the expectation as a measurement. A QC script
existed, but its warning threshold (245) was looser than the actual
requirement (255) — so the check "passed" work that didn't meet spec.

## The principle

Every factual claim in a deliverable must trace to one of:

1. a **measurement** (tool output, computed value, observed state),
2. a **source** (document, page, record — with date), or
3. an explicit **"unverified"** label.

"Should be fine" is not a fourth category. Neither is a check whose
threshold doesn't match the requirement it claims to enforce.

## The practice

1. **Measure, don't eyeball, anything with a numeric spec.** Pixel values,
   character counts, file sizes, dimensions, totals. If a script can check
   it, a script should check it.
2. **Set check thresholds to the requirement, not near it.** A 245 threshold
   for a 255 requirement is a rubber stamp. If a tolerance exists, state it
   and justify it.
3. **Keep a claim ledger** for any deliverable that matters: claim → evidence
   → method → date. See `templates/claim-ledger.md`.
4. **Report checks honestly, including the ones you didn't run.** "Corners
   measured 255 on all four; garment color not independently verified —
   needs your eye against the physical product" beats "all verified."
5. **When a claim turns out wrong, correct it at the same volume as the
   original claim.** Quiet fixes teach the human to distrust quiet periods.
   Say what was wrong, what the real value is, and what changed because of it.

## The sentence test

Before sending any status report, scan for sentences a skeptic could
challenge with "how do you know?" Each one needs a measurement, a source,
or an "unverified" — in the text, not in your head.
