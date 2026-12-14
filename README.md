# Agent Reliability Playbook

[![CI](https://github.com/p0styyyc/agent-reliability-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/p0styyyc/agent-reliability-playbook/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Status: field-tested](https://img.shields.io/badge/status-field--tested-brightgreen.svg)
![Incidents: 4 real](https://img.shields.io/badge/incidents-4%20real-orange.svg)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4.svg)

**Six ways AI agents quietly fail — and the working disciplines that fix them.**

> "An agent's claim is only as good as the check behind it. If there was no
> check, say so — *unverified* is a respectable status. A fluent guess
> presented as fact is not."

## Quick start

1. Read the six chapters in [`docs/`](docs/) — each opens with a real incident.
2. Copy the templates in [`templates/`](templates/) into your project.
3. Run [`tools/qc_check.py`](tools/qc_check.py) against your deliverables:
   thresholds equal the spec, values measured — not assumed.

```bash
python tools/qc_check.py ./your-deliverables
# Checked 19 files against spec.
# All checks pass — thresholds equal the spec, values measured, not assumed.
```

This playbook came out of real production work: an AI agent building a complete
Amazon UK product listing (images, A+ content, copy, upload packs) with a human
seller. Every failure below actually happened. Every fix below was applied to
the same project and verified in the same week.

The thesis: today's agents don't lack intelligence. They lack **self-knowledge
and discipline** — knowing when to verify, when to stop and ask, and when to
admit uncertainty. This repo turns those qualities into checklists, templates,
and small tools any agent workflow can adopt.

## The six failure modes

| # | Failure | What it looks like | The fix |
|---|---------|--------------------|---------|
| 1 | **Stale knowledge, confidently applied** | Agent writes product titles to a ~200-character limit; the platform had changed it to 75 two months earlier | Freshness rules: rules, prices, and policies are re-verified live before use ([docs/01](docs/01-freshness.md)) |
| 2 | **"Verified" without verification** | Agent reports image corners are pure white (255); actual pixels measured 247–249 | Claim discipline: every factual claim maps to a measurement, a source, and a date ([docs/02](docs/02-claim-discipline.md)) |
| 3 | **Weak project state** | Five design editions, two image sets, three copy versions — which one is current? | Single source of truth: manifest, superseded banners, one upload pack ([docs/03](docs/03-project-state.md)) |
| 4 | **Judgment/execution mismatch** | Strong at generating, weak at deciding what it may decide alone | Decision boundaries: explicit gates where a human must rule ([docs/04](docs/04-decision-boundaries.md)) |
| 5 | **Uncertainty hidden by fluency** | Third-party estimates stated like platform guarantees | Uncertainty labeling: separate fact, guidance, and guess ([docs/05](docs/05-uncertainty.md)) |
| 6 | **No cost sense** | Trivial questions trigger long tool chains; hard ones get shallow passes | Effort budgeting: match verification depth to stakes ([docs/06](docs/06-effort-budgeting.md)) |

## What's in here

- `docs/` — one short chapter per failure mode: the incident, the principle, the practice
- `templates/` — copy-paste artifacts: claim ledger, project manifest, decision sheet, QC checklist
- `tools/` — small scripts that enforce the disciplines (claim linting, file QC)
- `examples/` — the real incidents from the listing project, before and after the fix

## The core rule

> An agent's claim is only as good as the check behind it. If there was no
> check, say so — "unverified" is a valid, respectable status. A fluent guess
> presented as fact is not.

## Who this is for

- People running agents on real work (commerce, code, research, operations)
- Agent builders who want reliability patterns that survive contact with production
- Anyone who has been told "done and verified" and later found otherwise

## License

MIT. Take it, adapt it, argue with it.
