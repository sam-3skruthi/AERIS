# Project Status

_Last updated: 2026-11-26 (final pass). Authoritative detail: `nlp/docs/FINAL_HANDOVER.md`,
`nlp/docs/KNOWN_LIMITATIONS.md`, `nlp/docs/FINAL_PROJECT_AUDIT.md`._

## Phase
**Phase 1 — NLP / natural-language mission intelligence** (`nlp/`); application **AERIS — Autonomous
Swarm Mission Operations**. Phases 2–6 not started.

## Three verdicts
| | Verdict | One-line reason |
|---|---|---|
| **Software handover** | **PASS as a research prototype, with known defects** | 503 tests pass, 9 expected failures (negation defect); Qwen3-4B experimental; clean-install retest outstanding |
| **Research validation** | **FAIL** | every label is produced by the system's own components; no human data collected |
| **IEEE publication** | **FAIL** | manuscript is accurate, but the evidence is internally circular and the headline results are weak |

## Status detail
| Area | Status | Evidence |
|---|---|---|
| Contract, engine, 17 rules / 8 conflict classes, resolver | BUILT, known defects | 503 passed + 9 xfail; dataset replay 7856/7856; negation and resource-name defects open |
| Orchestrator, SQLite persistence, FastAPI | COMPLETE | persistence/API/orchestrator tests; acceptance #11 |
| AERIS frontend (6 destinations, pure black) | COMPLETE | 10 UI integration tests, browser inspection, `docs/screenshots/` |
| Rule interpreter (reference mode) | COMPLETE | acceptance 20/20 |
| Qwen3-4B interpreter | EXPERIMENTAL | acceptance 14/21 |
| Voice (local Whisper) | PARTIAL | synthesized audio verified; **microphone untested** |
| Dataset `final_v1` | frozen, validated, gold self-generated | `docs/EXPERIMENT_PROVENANCE_INVENTORY.md` |
| Final runs with provenance (283-turn LLM, full-split rules) | COMPLETE | `experiments/runs_final/`, git `013ea82` |
| Full-split LLM runs | **COMPLETE, verified** | `experiments/runs_fullsplit/` 1,569 turns each; independently recomputed |
| B1 whole-state baseline | COMPLETE, verified | 46/283 state match, below the 60/283 copy-input floor |
| Context analysis and safety audit | COMPLETE | primary endpoint succeeds on the full split; overall not significant; unsafe commits 20 vs 2 of 300 as run, 11 vs 2 under recorded validator policy (post hoc); harness policy defect open |
| Error analysis (12-class, stage-attributed) | COMPLETE | `docs/ERROR_ANALYSIS.md` |
| Related work (4 of 9 full text) | COMPLETE, not systematic | `docs/RELATED_WORK_REVIEW.md` |
| Human validation / independent challenge set | **PENDING — infrastructure only** | `independent/` is empty by design |
| IEEE manuscript | FINAL DRAFT, 7 pages | `nlp/paper/AERIS_manuscript_final.pdf`; author block unconfirmed |

## Git
Root repository; baseline `6005761`; no remote; nothing pushed.

## Needs a person
Author identifiers (two conflicting values for one co-author; withheld), the circulated paper PDF in `nlp/docs/reference/`,
contributors and annotators for the independent set, the manual microphone test, a clean install on a
second machine, and a decision on the nine unreviewed UI files.
