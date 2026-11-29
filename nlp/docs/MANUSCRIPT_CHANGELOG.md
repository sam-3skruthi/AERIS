# Manuscript change log

Source: `paper/manuscript.tex` → `paper/build/manuscript.pdf` (compiles with Tectonic, 0 errors;
layout warnings only). Previous version: the draft committed at baseline `6005761`.

| # | Change | Reason | Evidence |
|---|---|---|---|
| 1 | **Title**: "Transactional, Context-Aware Natural-Language Mission Revision for UAV Swarms: A Typed-State Framework and Synthetic Benchmark" → "Transactional Natural-Language Mission Revision for Multi-UAV Missions: A Typed-State Framework and Evaluation" | Pre-declared primary context endpoint failed; no swarm coordination exists in the system | `docs/CONTEXT_SUBSET_ANALYSIS_283.md` |
| 2 | **Abstract** rewritten: states the pre-registration outcome (primary endpoint not significant, one subset significant), the unsafe-commit count, and that no human validation or flight experiments exist | Abstract previously promised more than the experiments establish | Table I, Table II |
| 3 | **"We release a synthetic benchmark"** removed | Nothing is released; licence is Proprietary-Research | `pyproject.toml` |
| 4 | **"114 templates"** → "105 templates" | Manifest shows 105 distinct template ids actually used (114 registered) | `data/processed/final_v1/manifest.json` |
| 5 | **Results section** regenerated from `experiments/runs_final` (post-fix code, prompt v2) instead of the pre-fix runs | Old numbers predated the clarification-hijack fix and used a leaking prompt | `paper/generated/table_main.tex` |
| 6 | **New Table II**: six pre-registered context subsets, all reported including nulls, with Holm correction | Mentor comment 2; prevents post-hoc subset selection | `scripts/context_subset_analysis.py` |
| 7 | **Validator ablation downgraded** from a safety result to a harness sanity check, with the circularity spelled out; leave-one-out rule-coverage analysis added | Mentor comment 4 | `docs/VALIDATOR_RULE_COVERAGE.md` |
| 8 | **New Section VIII (Error Analysis)**: 12-class taxonomy, earliest-stage attribution, confusion matrices, two named root causes | Mentor comment 9 on weak clarification/conflict results | `docs/ERROR_ANALYSIS.md` |
| 9 | **Related work** rewritten from full texts of PEACE, Ping et al., UAVGENT, ReacTOD; per-work coverage table; "only abstracts were read" statement replaced with an accurate one | Mentor comment 6 | `docs/RELATED_WORK_REVIEW.md` |
| 10 | **ReacTOD** recited as the published TrustNLP 2026 paper (pp. 342–352, DOI 10.18653/v1/2026.trustnlp-main.21) | Mentor comment 5; verified against ACL Anthology | `paper/references.bib` |
| 11 | **PEACE** venue corrected to ICRA 2026 *Workshop* | arXiv Comments field | `paper/references.bib` |
| 12 | **B1** described as implemented-but-not-run with the hardware reason, instead of "not run" with no explanation | Mentor comment 3 | `scripts/run_b1_baseline.py` |
| 13 | **Dataset section** states the shared-implementation limitation as the primary threat and points to the specified human set, marked uncollected | Mentor comments 10 | `docs/INDEPENDENT_DATASET_PROTOCOL.md` |
| 14 | **Limitations** expanded from 7 to 9 numbered items, adding teacher-forcing, unrun B1, non-systematic review, seed variance | Transparency | `docs/KNOWN_LIMITATIONS.md` |
| 15 | **Author block** reduced to "withheld pending confirmation"; no repository URL asserted | Mentor comment 9 (identifier conflict); no public repo exists | `docs/RESPONSE_TO_MENTOR.md` |
| 16 | **Reproducibility section** added: per-run git commit, source-tree hash, model digest, prompt hash, seed, dataset hashes | Traceability of every reported metric | `scripts/run_eval.py` |
| 17 | Contributions reworded to claim a **combination and an evaluation protocol**, explicitly not a new mechanism | Novelty is not established by a non-systematic review | Section I |
| 18 | Context table formatting fixed (overfull box 79.96pt → within margins) | IEEE layout | compile log |

## Not changed, and why
- **No figures added.** An architecture figure and per-category plots are outstanding; tables only.
- **Full-split model results not included.** Runs launched, incomplete at writing; including partial data would misstate the scope.
- **No independent-set results.** No human data exists.
- **No claim that context helps generally**, despite the overall p=0.036, because that endpoint was not registered.

## Later revisions (after independent verification)
| # | Change | Reason |
|---|---|---|
| 19 | Context results reframed: the primary endpoint's failure is called a failed **confirmatory** test, and the surviving subset is labelled **exploratory — a hypothesis, not a demonstrated effect** | `scripts/verify_metrics.py` flags any non-primary subset as exploratory; promoting one after a failed primary endpoint is what pre-registration exists to prevent |
| 20 | Abstract wording aligned with the same distinction | consistency between abstract and results |

## Full-split revision (2026-11-26)
| # | Change | Reason |
|---|---|---|
| 21 | All model results replaced by the **complete 1,569-turn test split** (both systems), independently verified | mentor comment 1; `docs/METRIC_VERIFICATION_FULLSPLIT.md` |
| 22 | Context result reversed on the primary endpoint: it now **succeeds** (+0.090, Holm p=0.003). The earlier underpowered 283-turn failure is kept and reported alongside, with the nesting disclosed | the full split is the analysis of record; suppressing the negative would misrepresent the evidence |
| 23 | **New headline finding**: context raises unsafe commits from 2/300 to 20/300 while leaving overall state agreement statistically unchanged (p=0.16). Added to abstract, results and discussion | this is the most decision-relevant result in the paper |
| 24 | Title still conservative — "context-aware" **not** restored despite the primary endpoint passing | the overall effect is null and safety is worse; a title claim would imply a general benefit the data contradicts |
| 25 | Error analysis regenerated on the full split (760 failures; target 187, parameter 171, unsupported misfire 144, interpreter operation 96, spurious clarification 94) | traceability |
| 26 | B1 reframed from "not run (infeasible)" to "implemented, feasible, run in progress" | the infeasibility finding was wrong; corrected with measurements |
| 27 | Limitations updated: nested analyses, teacher-forcing, B1 pending, single seed/model | accuracy |

## Safety-audit revision (2026-11-26)
Rows 22-24 and 26-27 above are superseded where they differ from the rows below.

| # | Change | Reason |
|---|---|---|
| 28 | Added paired 2x2 unsafe-commit table, exact McNemar, Newcombe, clustered bootstrap, as run and under the recorded policy | marginal proportions do not establish paired significance |
| 29 | **Disclosed an evaluation-harness defect** (validator policy ignored for 12 dialogues); as-run numbers kept, corrected values labelled post hoc | found by the case audit; 9 of 20 P-LLM unsafe commits are artefacts |
| 30 | **Withdrew** "acting on a misread reference" and "tenfold / order of magnitude" | traces show wrong parameters and permissive deterministic code; the raw ratio includes harness artefacts |
| 31 | Added case audit and exploratory coreference concentration, with no causal claim | request: investigate the trade-off |
| 32 | "Pre-registered" changed to "pre-declared", with the limits of the git record | definitions share a commit with the 283-turn results; 92 full-split turns per run existed |
| 33 | Separated reference-resolution accuracy, state match and unsafe commits | they are different outcomes |
| 34 | Corrected "literature review conducted on full texts" to four of nine works | accuracy |
| 35 | B1 stated as incomplete, with no test result; the unverified 'one-time grammar compilation' explanation withdrawn | the 283-turn run had not finished at finalisation |
| 36 | Time-window root cause refined: the invented UAV name is necessary for the commit but removing it recovers the gold conflict in only 2/10; 5/10 readings also dropped "at" | scripted second check; the first hypothesis mostly failed |
| 37 | Added table of how commits were avoided on 180 gold-invalid turns | a lower unsafe rate is not conflict detection |
| 38 | Added negation-polarity finding, including three B2 inversions invisible to the unsafe metric | `docs/NEGATION_ANALYSIS.md` |
| 39 | NeLV marked abstract-only in related work; limitations now name absent annotations, challenge data and physical deployment | accuracy |
| 40 | Failing-turn count corrected from 760 to **759** (1,569 - 810); row 25 is superseded on this number | `docs/ERROR_ANALYSIS.md` |
| 41 | Removed overclaims that the model cannot influence the deterministic code and that a conflict never silently commits | contradicted by the unsafe-commit audit |
| 42 | Rule-grammar coverage restated from measured counts (1,115/1,569 turns; 56/103 test templates fully parsed) | '~35% by construction' was unverified |
| 43 | Abstract shortened; synthetic data and absent human validation made prominent; 'interpretation quality dominates' narrowed | accuracy and length |
| 44 | Fixed a broken introduction sentence, Table V column overflow, IEEE (Times) fonts, caption denominators and as-run labels; replaced internal notes in references with arXiv identifiers | found by inspecting the built PDF |
| 45 | **B1 completed (283 turns) and verified; added to setup, results and limitations.** Rows 26, 35 on B1 status are superseded | `docs/B1_EVALUATION_REPORT.md` |
| 46 | Reference [6] no longer says "Master's thesis" (the DSpace record states no degree); reference [1] gives the full workshop name | record re-check, 2026-11-26 |
