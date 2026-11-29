# Verification of the external manuscript candidate (2026-11-28)

Candidate audited: `AERIS_Final_Candidate_Package.zip`
(sha256 `1971a384d6e3dd327327dc96e2316a4d6449db06a260591ac6f9f56a0e4def0a`), extracted read-only
outside the repository. **Nothing in the candidate was modified, and no manuscript in this
repository was modified.** `paper/revised_phase2/` and `paper/overleaf/` are untouched.

Every number below was recomputed from the frozen split files and the saved per-turn predictions by
scripts that import nothing from the evaluation package:

```
.venv/bin/python analysis/overlap_sensitivity.py --out experiments/audit_phase2/overlap_sensitivity.json
```

## 1. One material error: the no-overlap difference is −0.21 pp, not −0.14 pp

The candidate reports, in `main.tex` Table VIII and in the prose of the new overlap section:

> No train overlap — 757/1,456 (52.06 %) versus 760/1,456 (52.20 %), **−0.14 pp**

The two counts are right. The percentage and the difference are not:

| quantity | candidate | recomputed |
|---|---|---|
| 757/1,456 | 52.06 % | **51.99 %** (51.9918 %) |
| 760/1,456 | 52.20 % | 52.20 % (52.1978 %) |
| difference | **−0.14 pp** | **−0.21 pp** (−0.2060) |

−0.21 pp is correct under either rounding convention. `CHANGE_REPORT.md` presents this as an
"Arithmetic correction", saying an earlier draft's −0.21 pp "was inconsistent with those fractions";
**that is backwards — the earlier −0.21 pp was right and the change introduced the error.**

The candidate also contradicts itself: `BENCHMARK_OVERLAP_SENSITIVITY_AUDIT.md` §2 gives −0.14 pp
while its own §3 bootstrap table gives −0.20 pp for the same quantity.

Nothing else depends on this value, and the conclusion it supports (the small overall lead does not
survive removing repeated wording) is unchanged and, if anything, slightly strengthened.

**Fix needed in three places:** Table VIII row "No train overlap"; the prose "757/1,456 (52.06 %)";
and `BENCHMARK_OVERLAP_SENSITIVITY_AUDIT.md` §2 and §3.

## 2. Everything else in the overlap analysis reproduces exactly

| claim | candidate | recomputed |
|---|---|---|
| train→test overlap | 58 strings, 113 test turns (7.2 %), 73 dialogues | identical |
| overlap turn verdicts | 83 COMMITTED, 8 NOT_APPLIED, 22 NO_CHANGE | identical |
| coreference turns inside the overlap | 88 of 113; 88 of the 312-turn subset | identical |
| train→dev | 89 strings, 313 dev turns | identical |
| dev→test | 52 strings, 104 test turns | identical |
| state exact, full test | 810/1,569 vs 792/1,569 (+1.15 pp) | identical |
| state exact, overlap | 53/113 vs 32/113 (+18.58 pp) | identical |
| state exact, no overlap | 757/1,456 vs 760/1,456 | counts identical (see §1) |
| coreference, all | 129/312 vs 101/312 (+8.97 pp) | identical |
| coreference, overlap | 29/88 vs 8/88 (+23.86 pp) | identical |
| coreference, no overlap | 100/224 vs 93/224 (+3.13 pp) | identical |
| unsafe, overlap / no overlap | 6/8 vs 0/8; 14/292 vs 2/292 | identical |
| false rejections, overlap / no overlap | 46/83 vs 81/83; 501/1,090 vs 526/1,090 | identical |
| test transitions | 1,173 / 300 / 96 | identical |

The candidate rounds the exact difference once (+8.97, +3.13). That is the better convention and
`analysis/overlap_sensitivity.py` now matches it.

## 3. Bootstrap intervals: same procedure, not the same numbers

Dialogue-clustered paired bootstrap, 20,000 resamples, seed 20261128, percentile intervals:

| endpoint | candidate | recomputed |
|---|---|---|
| full test | [−0.46, +2.78] | [−0.50, +2.76] |
| no train overlap | [−1.68, +1.29] | [−1.73, +1.28] |
| coreference, all | [+2.80, +15.36] | [+2.90, +15.38] |
| coreference, no overlap | [−2.56, +8.80] | [−2.51, +8.75] |

Agreement to within 0.10 pp, so the procedure is right, but a different random-number stream was
used and the candidate's exact figures **cannot be reproduced from anything in this repository**.
Every qualitative statement survives, including that the non-overlap coreference interval contains
zero. Either quote the values from the committed script, or state a tolerance. Do not publish
interval endpoints that no one can regenerate.

## 4. Replay conditions A–F and the paired safety table: confirmed

All six conditions already existed in `experiments/runs_phase2_replays/`. Every figure the
candidate quotes for conditions E and F matches those run summaries exactly: P-LLM E
803/1,569 · 9/300 · 177/593 · 589/1,173 and F 812/1,569 · 0/300 · 168/584 · 589/1,173;
B2 identical under both at 783/1,569 · 1/300 · 148/536 · 638/1,173. The wrong-commit attributions
(212/646 as run, 203/637 recorded-policy sensitivity, 201/635 Sprint-1, 177/593 and 168/584
Phase 2) are each attached to the right condition.

Table VII's relabelling is correct and an improvement: [0.031, 0.095] and [0.006, 0.058] are indeed
the Newcombe paired intervals in `docs/PAIRED_SAFETY_ANALYSIS.md`, the dialogue-bootstrap intervals
[0.031, 0.091] and [0.007, 0.054] are correctly moved to the prose, and the tabulated p-values are
the exact McNemar values (1.2 × 10⁻⁴, 0.022). The earlier table conflated the two interval types.

The candidate's treatment of condition F is correct and must be preserved: 0/300 is a post-hoc,
test-informed replay with the recorded policy, **not** a safety result.

## 5. Literature claims: verified directly, with a caveat

`RELATED_WORK_UPDATE.md` adds specific factual claims about two papers. Both papers were fetched in
this session and the claims hold:

- **MultiUAV-Plat** (arXiv 2606.31073): title, authorship and year correct; the abstract states
  "75 mission sessions, 1500 natural-language tasks, and 9396 validation checks"; the body states
  the six model entities, the create/update/query/delete control layer, task-allocation conflict
  checks, and a per-agent session context for multi-turn planning.
- **α³-Bench** (arXiv 2601.03281): title, authorship and year correct; it frames UAV operation as a
  "language-mediated control loop between an LLM-based UAV agent and a human operator"; the six
  evaluation pillars and the 6G network-robustness conditions are as described.

**Caveat:** roughly half of each paper's body was read (the HTML full text; the PDFs did not yield
usable text). "Targeted full text" is a fair label, but it is not a complete reading, and the
sections covering each paper's own experiments were not read.

**Repository inconsistency to fix:** `docs/RELATED_WORK_REVIEW.md` still lists α³-Bench as abstract
only and does not cover MultiUAV-Plat at all. If the paper's Table II claims targeted full text,
that document must record the same, or the manuscript and the repository disagree. An appendix
recording exactly what was verified has been added to it.

The depth change for Ping *et al.* ("Main body" → "Full text") matches
`docs/RELATED_WORK_REVIEW.md`, which already records "full text through Conclusion".

## 6. Build claims: confirmed

Compiled from the candidate directory with `tectonic main.tex`: **10 pages, zero overfull boxes, no
undefined citations or references.** The supplied `main.pdf` is 10 pages and was produced by pdfTeX,
consistent with the stated `pdflatex` + `bibtex` build. `references.bib`, `table_main.tex`,
`IEEEtran.*` and all six figure files are byte-identical to `paper/revised_phase2/`, so no as-run
result, table or figure was altered.

**Not verified:** the claim that all 10 pages were visually inspected. No page renderer is available
here, so layout, figure placement and table overflow were checked only through the LaTeX log.

## 7. Claim-check script: 11 findings, all false positives

`scripts/verify_manuscript_claims.py` reports 11 drifts against the candidate. Each reported value
(0.530, 0.472, 0.587, 0.898, 0.492, 0.541, 20/300, 0.505, 2/300, 0.297, 0.558) is present in
`table_main.tex`, which the manuscript `\input`s and the script does not read. The script matches
literal strings in `main.tex` only. As the handoff predicted, these are artefacts of older wording,
not manuscript errors. All eleven values were independently confirmed against the run records.

## 8. Items needing an author decision, not a correction

- **Title.** The candidate adopts the mentor's conservative title. The repository is already
  inconsistent: `docs/RESPONSE_TO_MENTOR.md` says that title was adopted, while both compiled PDFs
  use the original. Someone must choose.
- **Page count.** 10 pages against the previous 8. No venue is selected, so no limit is known.
- **Author block.** Unchanged from Phase 2 and still unconfirmed, including the unresolved
  identifier noted in `docs/RESPONSE_TO_MENTOR.md`.

## 9. What this verification does not establish

Reproducing a number proves the arithmetic, not the science. The gold labels are still produced by
the system's own components, the test split has now been inspected many times, and no human has
written or labelled a single evaluation turn. None of that changed today.
