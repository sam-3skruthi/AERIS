# Phase 3 handover (2026-11-28)

Nothing committed, pushed or published. Branch `main`, HEAD `77ef1be`; Sprint-1, Phase-2 and
Phase-3 changes are uncommitted in the working tree. **No manuscript was modified in this phase.**

## Status of the requested handoff items

| # | Item | Status | Evidence | Command | Result / remaining risk |
|---|---|---|---|---|---|
| 1 | Diff candidate against `paper/revised_phase2`, preserve both | completed | `docs/PHASE3_CANDIDATE_DISCREPANCIES.md` | `diff paper/revised_phase2/main.tex <candidate>/main.tex` | 90 changed lines; both preserved, candidate left outside the repository |
| 2 | Independently check every changed number, especially the overlap table and −0.14 pp | completed | same report §1–3 | `analysis/overlap_sensitivity.py` | **One material error: −0.14 pp should be −0.21 pp.** All other counts reproduce exactly |
| 3 | Verify Table VII Newcombe intervals and McNemar p-values | completed | report §4, `docs/PAIRED_SAFETY_ANALYSIS.md` | manual cross-read | Confirmed; bootstrap intervals correctly separated into prose |
| 4 | Verify conditions A–F, keep them unblended | completed | report §4, `experiments/runs_phase2_replays/*/summary.json` | existing summaries | All match; a new condition G was added and labelled informational |
| 5 | Run claim-check scripts, inspect each finding | completed | report §7 | `scripts/verify_manuscript_claims.py --manuscript <candidate>/main.tex` | 11 findings, **all false positives** (values live in `table_main.tex`, which the script does not read) |
| 6 | Run the full test and acceptance suites | completed | below | `uv run pytest -q`; `scripts/acceptance_test.py --interpreter rules` | **703 passed**, 0 expected failures; acceptance 20/20; ruff and mypy clean. Tests describe this source tree, not human language |
| 7 | Do not re-tune on test; use development data | completed for the deterministic code | `experiments/runs_phase3_dev/` | `analysis/dev_conditions.py` | Phase-3 changes measured on the dev split. **Blocked for the model:** no saved dev readings exist and no model was run |
| 8 | Keep the two human studies separate | completed | `docs/HUMAN_VALIDATION_READINESS.md`, `human_audit/assignment/` | `scripts/human_audit_assign.py --out human_audit/assignment` | Study 2's missing annotator assignment now generated; still **no annotations for either study** |
| 9 | Do not call the 20-item probe independent validation | followed | readiness doc, gate 2 | — | Probe is labelled a same-author development signal everywhere it appears |
| 10 | Author decisions | needs author | `AUTHOR_DECISIONS_REQUIRED.md` in the candidate | — | Title, author block, identifier, roster, release all unresolved |
| 11 | Decide venue before cutting 10 pages | needs author | report §8 | — | No venue selected; nothing was cut |
| 12 | Make further edits in a fresh directory | not started, by instruction | — | — | You asked for discrepancies to be reported before any further manuscript edit. `paper/revised_phase3/` has **not** been created |

## Engineering done in this phase

Two defects measured by the Phase-2 post-freeze probe are now fixed. Both are conservative surface
checks, not understanding.

| Defect | Before | After |
|---|---|---|
| Leftover clause text became a new place: "Survey Zone C tomorrow" created a place called *Zone C tomorrow* | 9 of 20 probe phrases changed the mission | **0 of 20** |
| A question was executed as an order: "Should we survey Zone C?" committed a survey | committed | refused with a clarification |

A place may now be **declared** only under a designator-like name (kind words, proper-name or code
tokens, and a closed list of ordinary modifiers such as *the*, *north*, *old*), at most four words.
Anything else becomes an unresolved reference and the operator is asked. A question may not commit:
the check runs only when something would otherwise change, so the benchmark's six questions, which
ask for unsupported actions, keep their UNSUPPORTED verdict.

**Cost and limits.** A real place whose name contains an ordinary lower-case word cannot be
introduced by language any more; it has to be declared explicitly with a designator name. The
question test is a word-and-punctuation pattern. The text safeguard still misses 14 of the 20 probe
readings when handed a reading that kept only the positive part — the place-name rule cannot help
when the reading names a perfectly valid place.

Verification: benchmark replay unchanged at **7,856/7,856** request and state agreement; 703 tests
pass; `tests/regression/test_phase3_place_and_question.py` covers both rules in each direction.

## Development-split measurement (the honest part)

The corrections were designed from test-split failures, so the test split cannot measure them. The
development split was never inspected turn by turn. Rule interpreter, each turn validated with its
dialogue's recorded policy, 1,573 turns:

| Code | P-rules state exact | unsafe | wrong commits | false rejections |
|---|---|---|---|---|
| Original `77ef1be` | 769/1,573 | 13/300 | 149/535 | 655/1,177 |
| Sprint 1 | 772/1,573 | 10/300 | 140/526 | 661/1,177 |
| Phase 2 | 772/1,573 | 10/300 | 140/526 | 661/1,177 |
| **Phase 3** | **776/1,573** | **5/300** | **84/469** | **713/1,177** |

B0 (no context): state 739 → 742 → 742 → **747**; unsafe 8 → 5 → 5 → **0**; wrong commits
126/477 → 117/468 → 117/468 → **64/415**; false rejections 708 → 714 → 714 → **762**.

Read it carefully:

- Unsafe commits fall and wrong commits fall sharply, on data not used to design the fixes.
- **False rejections rise every time**, by 58 turns for P-rules from original to Phase 3. The system
  is becoming more refusing, and that is most of how the other numbers improve.
- Phase 3 removed 6 of the 10 remaining unsafe commits but **introduced one new one** (`D01185.t06`,
  a cascade: an earlier refusal changed the dialogue context). Net −5, not a clean −6.
- Phase 2 is identical to Sprint 1 here. Its strict qualifier rule bites on model filler words, and
  the rule interpreter does not produce those. **The decisive comparison needs a model run on the
  dev split, which has never been done.** Until then, author decision 5 cannot be settled on
  evidence.
- This is still the project's own synthetic benchmark with its own gold labels.

For information only, the test split under Phase-3 code with the recorded policy
(`experiments/runs_phase2_replays/G_phase3code_recorded/`): P-LLM 813/1,569 exact, 0/300 unsafe,
165/582 wrong, 591/1,173 false rejections. The test split has been inspected repeatedly; **this is
not a held-out result** and must not be reported as one.

## Reproducibility

Every analysis added in this phase writes a manifest with the source-tree hash, a gzipped snapshot
of the exact source used, the dataset hashes, the seed and `"model_calls": 0`. Conditions never
overwrite: each run refuses if its output directory exists.

| Artefact | Script |
|---|---|
| `experiments/audit_phase2/overlap_sensitivity.json` | `analysis/overlap_sensitivity.py` |
| `experiments/runs_phase3_dev/{A..D}` | `analysis/dev_conditions.py` (select the code with `PYTHONPATH`) |
| `experiments/runs_phase2_replays/G_phase3code_recorded` | `analysis/replay_condition.py` |
| `experiments/audit_phase2/human_study_precision.json` | `analysis/human_study_precision.py` |
| `human_audit/assignment/` | `scripts/human_audit_assign.py` |
| `experiments/audit_phase2/benchmark_provenance.json` | `analysis/audit_benchmark_provenance.py` |

Known reproducibility gap, unchanged from Phase 2: the Sprint-1 patch files in
`experiments/runs_negationfix/` mix two path prefixes, so a single `git apply` misplaces three new
files. Use the source snapshots instead.

## Needs a person

1. The −0.14 pp correction, and whether to create `paper/revised_phase3/`.
2. Everything in the candidate's `AUTHOR_DECISIONS_REQUIRED.md`: title, authors, identifier, venue
   and page limit, roster semantics, release and licensing.
3. Author decision 5 (the strict qualifier rule) needs a dev-split model run first.
4. Whether the new place-name restriction is acceptable operationally — it forbids introducing a
   place whose name contains an ordinary lower-case word.
5. Recruitment, consent and ownership for both human studies.

## Publication position

Unchanged. The evaluation bookkeeping is now reproducible and the known defects are smaller, but
gold is still self-generated, no human has written or labelled an evaluation turn, one model, one
prompt and one seed were used, and the test split has been inspected many times. A carefully limited
workshop or work-in-progress submission remains plausible; a full conference research claim does not.
