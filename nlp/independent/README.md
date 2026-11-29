# independent/ — human-authored evaluation set (NO DATA COLLECTED YET)

Protocol: `../docs/INDEPENDENT_DATASET_PROTOCOL.md`. Everything here is infrastructure.

| Path | Contents | State |
|---|---|---|
| `CONTRIBUTOR_BRIEF.md` | what contributors are given (no examples, by design) | ready |
| `scenarios.csv` | 10 situation briefs for elicitation | ready |
| `schema.json` | annotation and adjudication schema | ready |
| `contributors.csv` | who wrote what, and their background | header only |
| `collected/` | one CSV per contributor | **empty** |
| `annotation/` | one CSV per annotator, built by `scripts/independent_build_sheet.py` | **empty** |
| `adjudicated/` | final labels + reasons | **empty** |

Workflow: collect → `scripts/independent_build_sheet.py` → annotate → `scripts/independent_agreement.py`
→ adjudicate → `scripts/run_eval_independent.py`.
