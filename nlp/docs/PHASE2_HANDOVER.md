# Phase 2 handover (2026-11-27)

Nothing committed, pushed or published. Branch `main`, HEAD `77ef1be`; sprint-1 and phase-2 changes are
uncommitted in the working tree. Pre-existing user changes were left alone.

## Priority status
| # | Priority | Status |
|---|---|---|
| 1 | Smartphone IMU provenance | **Cannot be done: no such data or claim in this repository.** The real benchmark was audited instead (`DATASET_PROVENANCE_AUDIT.md`) |
| 2 | DaRUS / window length | **Cannot be done: no such material.** No determination made (`DARUS_REPRODUCIBILITY_AUDIT.md`) |
| 3 | Evaluation policy runner | Done (`EVALUATION_POLICY_AUDIT.md`) |
| 4 | Correctness | A, C, D, E addressed within stated limits; B only partly (`REMAINING_CORRECTNESS_AUDIT.md`) |
| 5 | Experimental strengthening | **Request cut off mid-list.** Floor and existing systems compared; no new model runs (`BASELINE_ASSESSMENT.md`) |
| Paper | | New copy `paper/revised_phase2/` |

## Verification
- 652 tests pass, 0 expected failures; ruff clean; mypy clean for `src`; acceptance 20/20 (rules).
- Benchmark validation: 0 hard-check issues, 7,856/7,856.
- Live API on the final code: 12 checks passed (the six core workflows, conditional, replacement, unknown and
  registered UAV, resend) and key reuse returned HTTP 422. UI looked at for Mission Control only in this phase;
  other pages are covered by the automated UI tests.
- The 3 locally stored sessions restored on a copy of the database.
- 260 files hashed before phase-2 edits (experiments, data, paper copies, audit artifacts, submission,
  sprint-1 handover) are unchanged, except `experiments/audit_phase2/` which did not exist then.
- **Not run:** any live language model, voice, a user study, a visual check of the PDF.

## New and changed in phase 2
Added: `src/missionstate/context/resources.py`; tests `unit/test_evaluation_policy.py`,
`regression/test_phase2_correctness.py`, `regression/test_idempotency.py`; `analysis/replay_condition.py`,
`analysis/audit_benchmark_provenance.py`, `analysis/baseline_floor.py`; `experiments/audit_phase2/`,
`experiments/runs_phase2/`, `experiments/runs_phase2_replays/`; `paper/revised_phase2/`; the audit documents.
Changed: `evaluation/runner.py`, `context/{resolver,negation}.py`, `parsing/rules.py`,
`orchestration/{__init__,service,store}.py`, `api/app.py`, `ui/aeris/{app,client,research_data}.py`,
`ui/aeris/pages/{mission_control,research}.py`, `scripts/{run_eval,rule_leave_one_out}.py`.
UI edits after the replays do not affect the replayed pipeline.

## Decisions for the authors
1. Where is the IMU / DaRUS work, or was that text meant for another project?
2. The strict qualifier rule: keep it (fewer wrong commits, 18 + 10 lost correct turns) or relax it using
   dev-split evidence.
3. Whether the second correction round belongs in the paper.
4. The default UAV roster, and whether backup tasks should be rankable.
5. The rest of Priority 5.

## Publication readiness
**Not ready for a strong peer-reviewed claim.** Evaluation bookkeeping is now reproducible, but the central
weaknesses are unchanged: self-generated gold, no human data, one model, prompt and seed, template-clustered
turns, and a test split that has now been inspected repeatedly. New corrections cannot be validated on it.
The most valuable next evidence is the human-authored set with independent labels, run once on frozen code.
