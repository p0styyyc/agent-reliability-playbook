# Incident log — the listing project

Real failures from one week of agent-assisted production work, and what
changed after each. Names and numbers are from the actual project.

## 1. The void decision (stale rule)

- **What happened:** Three title options (157 / 154 / 137 chars) were
  presented for a human decision, based on a remembered ~200-char limit.
  The platform's current limit was 75.
- **Detection:** A background review checked the platform's own
  announcement (10 Jun 2026, effective 27 Jul 2026).
- **Fix:** Compliant title (64/75) + Highlights (114/125) prepared;
  correction sent leading with the agent's error; the automation
  template that encoded the old rule was updated so the error could not
  regenerate.
- **Discipline added:** [Freshness](../docs/01-freshness.md)

## 2. The rubber-stamp QC (unmeasured claim)

- **What happened:** Main images reported as "verified pure white."
  Corner pixels actually measured 247–249; the QC script's warning
  threshold was 245, below the 255 requirement.
- **Detection:** Independent pixel sampling during a later audit.
- **Fix:** Border-connected flattening to exactly 255 (garment pixels
  untouched), re-measured on all four corners of all five images;
  originals preserved; corrected copies clearly separated.
- **Discipline added:** [Claim discipline](../docs/02-claim-discipline.md)

## 3. Five editions, one truth (project state)

- **What happened:** Five A+ editions and multiple copy generations
  coexisted; the human risked uploading a superseded set.
- **Fix:** Single upload pack with START_HERE, manifest with hashes,
  superseded banners on voided files, preview sheets marked
  DO-NOT-UPLOAD.
- **Discipline added:** [Project state](../docs/03-project-state.md)

## 4. The honest gamble (uncertainty)

- **What happened:** Christmas FBA timing had no official deadline and
  conflicting third-party estimates.
- **Fix:** Presented as labeled guidance with four stock-location
  branches, each with its own prepared plan — instead of one confident
  prediction.
- **Discipline added:** [Uncertainty](../docs/05-uncertainty.md)
