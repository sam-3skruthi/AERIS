# Manuscript change report (2026-11-27)

Baseline: `paper/overleaf/main.tex` (7 pages; same as `submission/AERIS_overleaf.zip`). It was **not modified**.
Revised copy: this folder (`main.tex`, `main.pdf`). Compiled with `tectonic main.tex`: **8 pages**.
Line-level diff: `diff ../overleaf/main.tex main.tex`.

## Changes and their evidence
| Section | Change | Evidence |
|---|---|---|
| Title | unchanged: it already says "symbolic ... mission state" | - |
| Abstract | states the research focus; adds the post-hoc correction and its cost | `experiments/runs_negationfix/` |
| Introduction | removes the expansion "Autonomous Swarm Mission Operations"; states what AERIS is not; defines "safety" | scope in `CLAUDE.md` |
| Research question | now the transactional/typed-state question; the context comparison is a sub-question; says causality is not isolated | no ablation of the transaction design exists |
| Contribution 1, 4 | names resolution and validation; "integrity, not correctness"; adds the post-hoc correction | - |
| Negation Failures | scopes statements to the evaluated code; adds that the rule pipeline was exposed too | probe on commit `77ef1be`; `tests/regression/test_negation_safety.py` |
| New subsection + Table | post-hoc correction, as run -> corrected, labelled not held out | `experiments/runs_negationfix/README.md` |
| Discussion | answers the research question, including what the architecture did not constrain | case audit; new runs |
| Limitations | qualifier dropping; limits of the correction; weak B1; clustered turns vs McNemar | `docs/B1_EVALUATION_REPORT.md` |
| Conclusion, Data availability | consistent with the above; "reliable negation handling" -> "validated negation handling" | - |

**No primary result, table of as-run results, figure or reference was changed.** No citation was added.

## Reviewed, left unchanged
Gap, system architecture, benchmark, systems, protocol, results, error analysis, related work, references,
figures. All 15 cited keys exist in `references.bib` and no entry is uncited. Spot checks against saved data
agree: 759 failing turns, clarification F1 0.007, the paired as-run intervals, and the as-run table counts
(the two LLM and eight `runs_final` metric files recompute from their predictions).

The system description says every turn, including a failed one, is recorded. In the evaluated application
code an unexpected (non-parser) interpreter exception escaped without a record. This is now fixed; the sentence
is accurate for the current code. The evaluation runner does not use that application path.

`scripts/verify_manuscript_claims.py` was written for the wording of the earlier manuscript; on both the
baseline and this paper it reports "does not appear" for values that are phrased or tabulated differently.
It is **not** a completed number-by-number verification of this version.

## Needs a person before submission
1. **Page limit.** 8 pages now. Choose a venue; if the limit is 7, decide what to cut.
2. **Post-hoc subsection.** Decide whether to include it. Reviewers may see test-informed fixes as tuning on test.
   Keeping the "not a held-out result" wording is essential if it stays.
3. **Related work is incomplete.** Not systematic. Table "Closest Prior Work" marks several works as abstract only.
   Statements about those works need a full-text reading. Six further abstract-level works noted in
   `docs/RELATED_WORK_REVIEW.md` (uncommitted edit that predates this session) are not cited in this paper.
4. **ReacTOD figures** (636/683, retry limit of six) and every description of other works were **not** re-verified
   in this session; no web access was used for the manuscript.
5. **Novelty wording** ("the novelty we claim") rests on a small, non-systematic search. A narrower
   "to our reading" claim is safer.
6. **Author block** was left exactly as in the baseline. Names, order, affiliations, emails and identifiers need
   confirmation by the authors. `docs/RESPONSE_TO_MENTOR.md` says an identifier conflict was unresolved and
   that the manuscript carries no authors, and it names a different title: it is out of date or the paper is.
7. **Benchmark validity.** No human audit; the 150-turn human-authored set has **not** been collected.
8. **Case audit** used one analyst.
9. The statement that the validator-policy defect affects only nine P-LLM turns rests on the
   existing replay (`analysis/out/policy_summary.json`); the replay script was not re-run for this report.
