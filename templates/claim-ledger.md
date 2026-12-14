# Claim Ledger — [Deliverable name]

> Every factual claim in this deliverable, with its evidence. A claim without
> a row here is an opinion or an unverified statement and must be labeled as such.

| # | Claim | Evidence class | Evidence (measurement / source) | Checked |
|---|-------|----------------|----------------------------------|---------|
| 1 | Main image corners are RGB 255,255,255 | Measured | Pixel sampling script, 4 corners × 5 files | 2026-12-10 |
| 2 | Title limit is 75 chars incl. spaces | Sourced | Seller Central UK announcement, 10 Jun 2026 | 2026-12-11 |
| 3 | FBA Christmas check-in ≈ 1 week | Guidance | Third-party FBA planning source (not a platform guarantee) | 2026-12-12 |
| 4 | Fabric composition | **Unverified** | Not in supplier data — left blank, confirmation requested | — |

## Evidence classes

- **Measured** — tool output, computed value, direct observation
- **Sourced** — authoritative document or page, dated
- **Guidance** — third-party estimates and heuristics; useful, not binding
- **Unverified** — no evidence yet; the claim must not be stated as fact

## Rules

1. Numeric specs require *Measured*, with thresholds equal to the requirement.
2. Rules, prices, and policies require *Sourced* within the current task.
3. Anything *Unverified* is either omitted, labeled, or turned into a
   question for the human — never filled in plausibly.
