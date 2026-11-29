# Manuscript change report — Phase 4 (2026-11-29)

**Base:** the verified Phase-3 candidate (`AERIS_Final_Candidate_Phase3_Package.zip`,
sha256 `56e65d11cd5652f1f0c238cc394779f45b3d7a387285444075e1155d8bdf79c4`).
**This revision:** `paper/revised_phase4/`.

Untouched, as required: `paper/overleaf/`, `paper/revised_2026-11-27/`, `paper/revised_phase2/`,
and the supplied package itself. Diff with `diff <package>/main.tex paper/revised_phase4/main.tex`.

Compiled with `tectonic main.tex`: **10 pages, zero overfull boxes, no undefined citations or
references.** `references.bib`, `table_main.tex`, `IEEEtran.*` and all six figures are byte-identical
to `paper/revised_phase2/`, so no as-run result, table or figure was altered.

**Visual verification was not performed.** No page renderer is available in this environment; page
count, overfull boxes and undefined references were read from the LaTeX log. Someone must look at
the PDF before submission.

## What the Phase-3 candidate already had right

Verified before editing, and left alone: the −0.21 pp correction and 51.99 %; all six replay
conditions; the Newcombe-versus-bootstrap separation in Table VII; "internally pre-specified"; the
96 `NO_CHANGE` turns and the explicit denominators; the 113 repeated utterances; the gold-state
reset per turn; synthetic gold kept apart from human validation; and the title and author block.
Details in `docs/PHASE4_BASELINE.md`.

## Changes made in this revision

| # | Change | Evidence |
|---|---|---|
| 1 | Bootstrap provenance: replaced "should be regenerated … before final submission" with a statement that the endpoints **were** regenerated from the committed script, which is explicitly seeded, resamples whole dialogues keeping paired outcomes together, and is byte-identical on repeated runs | `analysis/overlap_sensitivity.py`; `experiments/audit_phase2/overlap_sensitivity.json` |
| 2 | **New Section VI-K and Table V**: the development-split measurement of all three correction rounds, including the rise in false rejections and the one newly introduced unsafe commit | `experiments/runs_phase3_dev/{A..D}` |
| 3 | Added the place-name measurement (no gold-declared name is refused on either split) and the post-freeze probe result (9/20 → 0/20), with the probe labelled same-author development evidence | `docs/PHASE4_ENGINEERING_AUDIT.md` §B; `experiments/audit_phase2/post_freeze_probe_results.json` |
| 4 | Condition G now appears with its numbers and its status: a Phase-3 test-split replay, post hoc, not held out | `experiments/runs_phase2_replays/G_phase3code_recorded/summary.json` |
| 5 | Four limitations added: resource-name and roster semantics including the missing sensor registry; the place-name restriction's cost; single-process resend protection; and "selected sections" reading depth | `docs/PHASE4_ENGINEERING_AUDIT.md` §D–E |
| 6 | Qualified the Phase-2 correction's cost: 16 of the 18 lost P-LLM turns and 9 of the 10 B2 turns use a template occurring only in the test split, against a 46 % base rate, so the rule refuses more often on unfamiliar wording | condition C vs E predictions + frozen split template ids |
| 7 | Fixed the one overfull box introduced by the new table | LaTeX log: 0 overfull |

## Claim-to-evidence table

Every number stated in the manuscript, with where it is checkable. Values marked **verified** were
recomputed in this phase from the saved records by scripts that import nothing from the evaluation
package.

| Claim in the manuscript | Value | Source | Status |
|---|---|---|---|
| Benchmark size and split | 1,260 / 7,856; 756/252/252 | `experiments/audit_phase2/benchmark_provenance.json` | verified |
| Test transitions | 1,173 COMMITTED, 300 NOT_APPLIED, 96 NO_CHANGE | same | verified |
| Exact train/test wording overlap | 58 strings, 113 turns (7.2 %), 73 dialogues | `experiments/audit_phase2/overlap_sensitivity.json` | verified |
| Train/dev and dev/test overlap | 89 strings / 313 turns; 52 strings / 104 turns | same | verified |
| Full-test state exact | 810/1,569 vs 792/1,569; p = 0.165 | `docs/CONTEXT_SUBSET_ANALYSIS.md`; condition A | verified |
| Coreference endpoint | 129/312 vs 101/312, +0.090, CI [0.038, 0.141], Holm p = 0.003 | `docs/CONTEXT_SUBSET_ANALYSIS.md` | verified |
| No-overlap state exact | 757/1,456 (51.99 %) vs 760/1,456 (52.20 %), −0.21 pp | overlap JSON | verified |
| Coreference by overlap | 29/88 vs 8/88; 100/224 vs 93/224 (+3.13 pp) | overlap JSON | verified |
| Four bootstrap intervals | [−0.50, +2.76], [−1.73, +1.28], [+2.90, +15.38], [−2.51, +8.75] | overlap JSON | verified, deterministic |
| Unsafe commits, as run | 20/300 vs 2/300 | condition A | verified |
| Newcombe RD intervals | 0.060 [0.031, 0.095]; 0.030 [0.006, 0.058] | `docs/PAIRED_SAFETY_ANALYSIS.md` | verified |
| Dialogue bootstrap and sign test | [0.031, 0.091], [0.007, 0.054]; p = 1.2e-4, 0.022 | same | verified |
| Replay conditions A–D | 20/300, 11/300, 19/300, 10/300 unsafe | `experiments/runs_phase2_replays/*/summary.json` | verified |
| Replay conditions E–F | 9/300 and 0/300 unsafe; 177/593 and 168/584 wrong | same | verified |
| Condition G | 813/1,569 exact, 0/300 unsafe | same | verified |
| Development split, rule systems | Table V | `experiments/runs_phase3_dev/*/summary.json` | verified |
| Place names refused by the new rule | 0 of the gold-declared names, both splits | `docs/PHASE4_ENGINEERING_AUDIT.md` §B | verified |
| Post-freeze probe | 0/20 after, 9/20 before | `experiments/audit_phase2/post_freeze_probe_results.json` | verified |
| Strict-rule cost concentrates on test-only templates | 16/18 and 9/10 vs 46 % base rate | conditions C and E + frozen split | verified |
| Copy-input floor | 396/1,569 | `experiments/audit_phase2/baseline_floor.json` | verified |
| B1 whole state | 46/283 vs a 60/283 floor | `docs/B1_EVALUATION_REPORT.md` | from Phase 2 |
| Error analysis, 759 failing turns | Table VIII | condition A predictions | verified |
| Interpreter comparison | 1,557/1,569 interpreted; op. acc. 0.887 vs 0.560; 454 rule parse failures; state 0.516 vs 0.365 | condition A predictions | verified |
| Rule grammar parses every turn of 56 of 103 templates | 56/103 | condition A + frozen test split | verified |
| Clarification F1 and false-rejection rate | 0.007; 0.466 | `experiments/runs_fullsplit/.../metrics.json` | verified |
| Validator ablation | 13/300 vs 56/300, 43 vs 0 discordant; 4 of 17 rules change an outcome | condition A + `docs/VALIDATOR_RULE_COVERAGE.md` | verified |
| ReacTOD 636/683 (93.1 %) | as cited | the published paper | **not re-verified in this phase** |
| MultiUAV-Plat 75 / 1,500 / 9,396 | as cited | arXiv 2606.31073, fetched and checked | verified Phase 3 |
| α³-Bench framing and pillars | as cited | arXiv 2601.03281, fetched and checked | verified Phase 3 |

## Deliberately not changed

- **Title, author block, identifiers.** Author decisions; `docs/RESPONSE_TO_MENTOR.md` and the
  compiled PDFs still disagree about the title, and that disagreement is for the authors to settle.
- **Page count.** 10 pages. No venue is chosen, so nothing was cut to meet an assumed limit.
- **The as-run results table.** `table_main.tex` is untouched.
- **The development-split model evaluation.** A live Qwen3-4B run on the development split was
  started in this phase and is reported separately in `docs/PHASE4_DEV_LLM_EVALUATION.md`. It is
  **not** in the manuscript: it is development data, and the strict-qualifier decision it informs is
  an engineering decision, not a paper result. If the authors later want it in the paper, it belongs
  beside Table V with the same "development data, not held out" framing.

## Still needs a person

1. Look at the compiled PDF, page by page.
2. Settle the title, the author block and the unresolved identifier.
3. Choose a venue, then decide what to cut — the overlap sensitivity and the related-work
   comparison are the two sections a reviewer would miss most.
4. Decide whether all three correction rounds belong in the main paper or whether the later ones
   move to supplementary material.
5. Re-verify the ReacTOD figures against the published paper; they have not been re-checked since
   the original reading.
