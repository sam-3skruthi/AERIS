# Phase 4 baseline and package verification (2026-11-28)

## Repository state

| | |
|---|---|
| Branch | `main` |
| HEAD | `77ef1be` ("Final delivery handover") — **unchanged**, as expected |
| Remote | none configured |
| Worktrees / stashes | one worktree, no stash |
| Uncommitted paths | 74 (Sprint 1, Phase 2, Phase 3 and pre-existing user edits) |

Nothing was reset, cleaned, rebased, committed or pushed. Pre-existing user changes
(`submission/README.md`, `docs/RELATED_WORK_REVIEW.md`, the untracked PDFs and `paper/overleaf/`)
are intact. Sprint 1, Phase 2 and Phase 3 remain uncommitted in the working tree; the authoritative
record of each is its source snapshot under `experiments/runs_*/`, not the working tree.

## Package

`AERIS_Final_Candidate_Phase3_Package.zip`,
sha256 `56e65d11cd5652f1f0c238cc394779f45b3d7a387285444075e1155d8bdf79c4`, 21 files, extracted
read-only to a temporary directory outside the repository. It is a manuscript and handover package:
it contains **no source code and no experiment records**, so no repository file was replaced on the
strength of a matching name.

New since the previous package: `PHASE3_REVIEW_ADDENDUM.md` and `main.bbl`.

## Verification against the repository

### Resolved — the material error from Phase 3 is fixed

The previous candidate's `−0.14 pp` has been corrected to `−0.21 pp`, and `52.06 %` to `51.99 %`,
in `main.tex`, `BENCHMARK_OVERLAP_SENSITIVITY_AUDIT.md` and `CHANGE_REPORT.md`. The underlying
counts (757/1,456 and 760/1,456) are unchanged and remain correct. Recomputed here as
−0.2060 pp → **−0.21 pp**. Agreed.

The candidate also replaced its bootstrap endpoints with the repository audit script's values. All
four now match `experiments/audit_phase2/overlap_sensitivity.json` exactly:

| endpoint | candidate and repository |
|---|---|
| full test | [−0.50, +2.76] pp |
| no train overlap | [−1.73, +1.28] pp |
| coreference, all | [+2.90, +15.38] pp |
| coreference, no overlap | [−2.51, +8.75] pp |

### One residual mismatch, now fixed in the repository

The candidate reports the no-overlap coreference difference as **+3.13 pp**; the committed JSON said
+3.12. The exact value is 7/224 = 3.125 pp, and Python's default rounding is half-to-even, which
produces 3.12. `analysis/overlap_sensitivity.py` now rounds half away from zero, the convention the
paper uses, so the committed JSON reads +3.13 and matches the manuscript. No other reported value is
affected by the rounding mode.

### Bootstrap procedure checks (all pass)

Run twice, the script produces **byte-identical** output, and the committed JSON equals a fresh run.
The RNG is explicitly seeded (20261128), 20,000 replicates, and the resampling unit is the whole
test dialogue — 252 dialogues for the full-test and no-overlap endpoints, 144 and 103 for the two
coreference endpoints. Paired P-LLM/B2 outcomes stay together inside each resampled dialogue. The
whole analysis regenerates from the frozen split files and the saved predictions alone.

### Overlap counts — every requested value confirmed

58 strings · 113 test turns (7.2 %) · 73 test dialogues; 83 COMMITTED, 8 NOT_APPLIED, 22 NO_CHANGE;
88 overlapping coreference turns of 312; train→dev 89 strings / 313 dev turns; dev→test 52 strings /
104 test turns. Identical to the candidate.

Exact wording overlap is a property of the split, not evidence of memorisation: no system was
trained on these data. The full-test results remain primary; the no-overlap analysis is post hoc.

### Replay conditions — all seven confirmed from the stored summaries

| Condition | P-LLM unsafe | P-LLM wrong commits | state exact |
|---|---|---|---|
| A original code, default policy (as run) | 20/300 | 212/646 | 810/1,569 |
| B original code, recorded policy | 11/300 | 203/637 | 819/1,569 |
| C Sprint 1, default policy | 19/300 | 201/635 | 811/1,569 |
| D Sprint 1, recorded policy | 10/300 | 192/626 | 820/1,569 |
| E Phase 2, default policy | 9/300 | 177/593 | 803/1,569 |
| F Phase 2, recorded policy | 0/300 | 168/584 | 812/1,569 |
| G Phase 3, recorded policy (informational) | 0/300 | 165/582 | 813/1,569 |

These are different analyses, not interchangeable corrections. F and G are test-informed replays on
a split that has been inspected many times; neither is a held-out safety result.

### Build claims confirmed

Compiled from the package with `tectonic main.tex`: **10 pages, zero overfull boxes, no undefined
citations or references.** The supplied `main.pdf` is 10 pages, produced by pdfTeX. `references.bib`,
`table_main.tex`, `IEEEtran.*` and all six figures are byte-identical to `paper/revised_phase2/`, so
no as-run result, table or figure was altered. The related-work coverage column now reads
4 × "Full text", 2 × "Abstract", 2 × "Selected sections", which matches what was actually read.

## Material discrepancy found in Phase 4: the environment record is stale

`docs/ENVIRONMENT_AUDIT.md` describes the development machine as 8 GB RAM, integrated Intel GPU, no
CUDA, and **"Ollama: not installed"**. That is no longer true of the machine this phase ran on:

| | Documented | Actual |
|---|---|---|
| CPU | Intel | Apple M5 |
| RAM | 8 GB | 24 GB |
| Ollama | not installed | installed (`/opt/homebrew/bin/ollama`) |
| Models | none | `qwen3:4b`, `qwen3:14b`, `qwen3.5:9b` |

`qwen3:4b` is present with digest `359d7dd4bcda…`, **the exact digest recorded in the full-split
test runs**, and `prompt_fingerprint("v2")` reproduces the recorded hash
`482cc7e8d803dc08…`. Measured throughput is about 2.9 s per turn, so a full 1,573-turn development
run takes roughly 75 minutes per system.

Consequence: the Phase-3 handover's statement that no development-split model run was possible is
**no longer true**, and the blocker on author decision 5 (the strict qualifier rule) is removable.
That run is Part 4 of this phase and is reported in `docs/PHASE4_DEV_LLM_EVALUATION.md`.

Caution for reproducibility: results produced on this machine are not comparable on speed with the
historical runs, which were made on the older machine. Latency figures must never be pooled across
the two. `docs/ENVIRONMENT_AUDIT.md` needs updating by the authors, with both machines recorded.

## Not verified here

Visual page-by-page layout of the candidate PDF (no page renderer is available; only the LaTeX log
was inspected), and anything about the author block, title, venue or licensing, which remain author
decisions.
