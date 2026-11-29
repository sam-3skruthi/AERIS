# Sprint handover, 2026-11-27

Nothing was committed, pushed or published. Base commit: `77ef1be`.

## Baseline (before changes)
- Branch `main`. Already modified or untracked, left untouched: `docs/RELATED_WORK_REVIEW.md`,
  `../submission/README.md`, `.DS_Store`, the two conference PDFs, `paper/overleaf/`, the Overleaf zip.
- 503 passed + 9 expected failures (negation). ruff and mypy clean.
- Stored `metrics.json` of `runs_fullsplit` (2) and `runs_final` (8) recompute from predictions.
- Replaying the full-split model outputs through the unmodified code: 0 mismatches, 2 x 1,569 turns.

## After
- **574 passed, 0 expected failures.** ruff and mypy (`src`) clean. `scripts/acceptance_test.py --interpreter rules`: 20/20.
- Benchmark validation: 0 hard-check issues; request and state 7,856/7,856.
- 229 pre-existing files under `experiments/ data/ paper/ human_audit/ independent/ analysis/out/ ../submission/`
  were hash-checked as unchanged (checked before the documentation notes were added; the new items are extra files).
- **Not run:** any live language-model evaluation or Qwen/UI test, voice or microphone test, clean install on
  another machine.

## Bugs fixed (each has a regression test)
| # | Defect | Effect before |
|---|---|---|
| 1 | Partial vocabulary match discarded negators | "Don't patrol Sector A", "Never survey Zone C" committed positive tasks in the rule pipeline |
| 2 | No check of the final change against the operator's words | a model reading that dropped "don't" could commit |
| 3 | `negated=true` plus a change verb applied the change | "don't cancel" could cancel |
| 4 | Restriction phrases grounded as actions or "keep" | "stay out of X" became *hold at X* |
| 5 | A negated clarification answer selected the negated candidate | "not the patrol" moved the patrol |
| 6 | Grammar built place names from clause text | e.g. `Z-C-BUT-DO-NOT-ENTER-D`, dropping the prohibition |
| 7 | "Hold off on patrolling X" committed a hold task | found in final probing |
| 8 | Timed removal / incomplete ordering silently dropped | "cancel ... in 10 minutes" cancelled immediately (model-shaped reading) |
| 9 | Memory advanced before the SQLite write | a failed write left unpersisted state; turn ids could collide on restore |
| 10 | Non-parser interpreter exceptions escaped | no turn record, HTTP 500 |
| 11 | Unreplayable stored session | HTTP 500 and a stuck UI; now 409 and a "new mission" button |

Bug 11 has no dedicated API/UI test (the underlying replay check was already tested). Bugs 9 and 10 were found
by reading the code and then reproduced.

Retry behaviour: invalid-then-valid model output commits exactly once (new test). There is still **no
idempotency key** in the API: if a client times out and the user resends, the instruction can be applied twice.
The UI warns the user to check history first.

## Known unresolved
- The negation check is a **word list**. Wording outside it can still be misread. It does not determine scope.
- **Over-refusal:** mixed instructions ("survey A but do not enter B") are refused and must be split.
  False rejections rose in every post-fix comparison.
- Rule pipeline: "Instead of surveying Zone C, patrol Zone D" commits the patrol of D (the intended action),
  but "instead" wording is not otherwise analysed. "Skip Zone B" is treated as cancelling the task there.
- Any string is still accepted as a UAV name (the main cause of 10 audited unsafe commits).
- A priority stated on a backup task is still ignored without notice.
- Evaluation runner still ignores per-dialogue validator policy.
- The Decision Trace cannot show which phrase mapped to which object (the API does not expose it).
- `analysis/safety_replay.py` now reports 49 and 31 mismatches **because it replays with current code**.
  To reproduce the paper's results and replays, check out `77ef1be`.
- Sessions stored by older code may fail to replay (fail closed). The 3 local ones restored on a copy.

## Frontend acceptance (rule interpreter, real API; checked by Claude, no first-time-user study)
| Criterion | Result |
|---|---|
| Purpose clear quickly | one-sentence purpose and scope on every page; the 10-second claim needs a real new user |
| Current mission and version | stat strip plus task cards |
| Enter an instruction | typed with real keystrokes in the browser |
| Committed / rejected / clarification | colour, label and headline; seen for committed, conflict, clarification, unsupported, no change |
| Why | "Why" list on the outcome card; stages in Decision Trace |
| Inspect resulting state | Mission State with version slider and raw JSON expander |

Browser: desktop 1280 px (all five sections viewed at least once; Decision Trace and Mission State were viewed
before the last small text changes); 375 px Mission Control with no horizontal scroll (other pages not viewed
at phone width). Voice expander not exercised.

Six required workflows over HTTP, all passed: valid v1->v2; conflicting, ambiguous, negated, unsupported and
no-change all stayed at v2 with identical state. Re-run and passed on a restarted server with the final code.

## Experiment audit
- As-run: P-LLM 20/300 vs B2 2/300 unsafe; post-hoc policy-corrected 11 vs 2. Kept separate in the UI and paper.
- Model, digest, prompt hash and seed are recorded in the run configs and copied into the replay manifest.
  This session did not re-hash prompts or query the model runtime.
- The `runs_final` set was verified for metric recomputation; the older `runs`, `runs_postfix` and B1 were not
  re-verified.
- B1 scores below the copy-input floor (46 vs 60 of 283): it is a weak baseline.
- Benchmark agreement is self-consistency. No human audit; the 150-turn human-authored set is **not** collected.
- Negation effect on saved results and post-fix numbers: `experiments/runs_negationfix/README.md` (not held out).

## Manuscript
`paper/revised_2026-11-27/` (`CHANGE_REPORT.md` lists changes and the claims needing a person). 8 pages.

## Publication readiness
**Not ready for a peer-reviewed research claim.** Reasonable as an honestly framed workshop or work-in-progress
paper after the authors check the items in the change report. Blocking for a stronger venue: self-generated gold
labels, no human data, one model/seed/prompt, a weak rule baseline and a weak B1, post-hoc safety analysis, and
a non-systematic literature review. This is an assessment, not a reviewer decision.

## Files
Modified: `.streamlit/config.toml`; `src/missionstate/` `api/app.py`, `context/{resolver,vocabulary}.py`,
`orchestration/service.py`, `parsing/rules.py`, `ui/aeris/{app,components,research_data,theme,view_models}.py`,
`ui/aeris/pages/{history,mission_state,research}.py`; `scripts/{acceptance_test,capture_screenshots}.py`;
`tests/integration/test_aeris_ui.py` (updated for the new pages; five parametrised outcome checks added);
`tests/regression/test_negation_polarity.py` (xfail markers removed, assertions unchanged); three docs (notes).
Removed (in git history): `ui/aeris/pages/{command,overview,validation}.py`.
Added: `context/negation.py`; `ui/aeris/pages/{mission_control,decision_trace}.py`;
`tests/regression/{test_negation_safety,test_state_integrity}.py`; `analysis/negation_fix_replay.py`;
`experiments/runs_negationfix/`; `paper/revised_2026-11-27/`; this file.

## Run
`scripts/run_app.sh` from `nlp/`, then open http://localhost:8501.
