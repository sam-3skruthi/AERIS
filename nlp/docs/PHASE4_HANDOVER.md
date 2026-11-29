# Phase 4 handover (2026-11-29)

Nothing committed, pushed or published. Branch `main`, HEAD `77ef1be`. Sprint 1, Phase 2, Phase 3
and Phase 4 are all uncommitted in the working tree; the authoritative record of each is the
`source_snapshot.tar.gz` inside its run directories, not the working tree.

The headline of this phase: **the development-split model evaluation that three handovers recorded
as impossible is now done.** `docs/ENVIRONMENT_AUDIT.md` was stale — this machine has Ollama and
`qwen3:4b` at the exact digest used by the historical runs.

---

## A. Independently verified results

Recomputed from the frozen split files and the saved per-turn predictions by scripts that import
nothing from the evaluation package. Report: `docs/PHASE4_BASELINE.md`.

| Claim | Verdict |
|---|---|
| The Phase-3 package fixed the −0.14 pp error | **Confirmed.** It now reads 757/1,456 = 51.99 %, 760/1,456 = 52.20 %, −0.21 pp |
| All four bootstrap endpoints | Match the committed JSON exactly: [−0.50, +2.76], [−1.73, +1.28], [+2.90, +15.38], [−2.51, +8.75] |
| Bootstrap is seeded, dialogue-level, paired, deterministic | **Confirmed.** Byte-identical on repeated runs; 252/252/144/103 dialogues resampled |
| Overlap counts (58 / 113 / 73; 83-8-22; 88 of 312; 89/313; 52/104) | All identical |
| Replay conditions A–G | All seven match the stored summaries; A reproduces every stored prediction |
| Table VII Newcombe intervals and McNemar p-values | Confirmed against `docs/PAIRED_SAFETY_ANALYSIS.md` |
| Every other manuscript number | 1,557/1,569 interpreted; op. acc. 0.887 vs 0.560; 454 rule parse failures; 759 failing turns; clarification F1 0.007; ablation 13/300 → 56/300 with 43 vs 0 discordant; 56 of 103 templates; 4 of 17 rules — **all verified** |
| Manuscript compiles | 10 pages, 0 overfull boxes, no undefined citations or references |

One residual mismatch found and fixed: the committed JSON rounded the coreference no-overlap
difference half-to-even (3.12) while the paper rounds half-up (3.13). The script now rounds half-up
and the two agree.

**Material discrepancy found:** `docs/ENVIRONMENT_AUDIT.md` describes an 8 GB Intel machine with no
Ollama. The actual machine is an Apple M5 with 24 GB and a working Ollama holding `qwen3:4b`
(digest `359d7dd4bcda…`, the historical digest) and reproducing prompt v2's hash
`482cc7e8d803dc08…`. Latency must never be pooled across the two machines. The authors should update
that document.

## B. Engineering implemented and tested

Report: `docs/PHASE4_ENGINEERING_AUDIT.md`. Verification at the end of the phase: **716 tests pass**
(382 unit, 82 integration, 223 regression, 29 acceptance), ruff and mypy clean, acceptance script
20/20, benchmark replay 7,856/7,856, and the 3 stored user sessions still restore.

| Area | Outcome |
|---|---|
| **Backup priority** | The disagreement is resolved in favour of the code and the gold. Gold ranks an existing backup on exactly 2 turns and never creates one with a priority; `priority.py`'s "backups are never ranked" described `rerank`'s internals and read as a contract it does not implement. Documentation corrected, implementation unchanged, **no gold label touched**, four tests added including one pinning the gold evidence. |
| **Decision Trace phrase→object** | Closed. The resolver always kept an audit trail of resolved references; it was being discarded at the orchestrator boundary. `TurnRecord.reference_bindings` now carries it and the UI lists "the survey" → `T-1 (survey Zone A)`. Survives restart. |
| **Place-name restriction cost** | Measured, not guessed: **zero** of the gold-declared place names are refused on either split. All 170 (dev) and 192 (test) firings are grammar mis-parses that previously became spurious places. |
| **Idempotency across processes** | Measured. A second process that restores the session replays the first record correctly. If both processes hold the session, SQLite refuses the duplicate — **no double-apply, stored state stays correct** — but the caller gets an error and that process's cache goes stale. Not required under the documented single-process deployment; both behaviours pinned by tests. |
| **Resource identity** | Documented precisely: shape rule always; roster for UAVs only; **no sensor registry exists**; the evaluation runner used no roster; language can never register a resource, only assign one; registered ≠ present in state; `UAV-1…8` is a demonstration setting. |

## C. Development-only results

Report: `docs/PHASE4_DEV_LLM_EVALUATION.md`. The development split was never inspected turn by turn,
so it is the right place to decide code questions — but it is still the project's own synthetic
benchmark with its own gold labels. **It is not held out and it is not human validation.**

Rule interpreter, all four code versions, full development split (1,573 turns):

| Code | P-rules state exact | unsafe | wrong commits | false rejections |
|---|---|---|---|---|
| original | 769 | 13/300 | 149/535 | 655/1,177 |
| Sprint 1 | 772 | 10/300 | 140/526 | 661/1,177 |
| Phase 2 | 772 | 10/300 | 140/526 | 661/1,177 |
| **Phase 3** | **776** | **5/300** | **84/469** | **713/1,177** |

Read it with the trade-off visible: unsafe and wrong commits fall, but **false rejections rise by 58
turns**, and most of the improvement is the system refusing more. Phase 3 removed six unsafe commits
and **introduced one new one** (`D01185.t06`), a cascade where an earlier refusal changed a later
turn's context.

### The live model evaluation three handovers said was impossible

`docs/ENVIRONMENT_AUDIT.md` was stale: Ollama is installed and holds `qwen3:4b` at the **exact
digest** of the historical runs, with prompt v2's hash, temperature and seed all reproducing. A live
run was therefore possible for the first time: 48 dialogues / 282 turns, all 16 families, both
systems, under the original source tree, each turn validated with its recorded policy.

| System | Code | State exact | Unsafe /48 | Wrong commits | False rejections /222 |
|---|---|---|---|---|---|
| P-LLM | original (live) | 162 | 3 | 34/139 | 86 |
| P-LLM | **Phase 2** | **163** | **0** | **27/130** | **92** |
| B2 | original (live) | 157 | 0 | 25/122 | 100 |
| B2 | **Phase 2** | **156** | **0** | **21/117** | **105** |

The strict qualifier rule removes **all three** P-LLM unsafe commits — the audited "5 minutes"
becomes-a-UAV failure — introduces none, cuts wrong commits for both systems, and leaves exact-state
agreement unchanged to within one turn. Replaying the original code reproduces the live run exactly
(0 differing turns), which is what makes the other replays trustworthy.

**The finding that matters most, and the one that stops this being good news:** on the test split the
same rule cost 18 P-LLM turns and 10 B2 turns, against 2 and 1 here. Of those test-split losses,
**89 % and 90 % use a template that appears only in the test split**, against a 46 % base rate. The
development split has 51 templates, all shared with training; the test split has 103, of which 54 are
held out. **The development split systematically understates this rule's cost on unfamiliar
wording.**

**Recommendation on author decision 5: retain the strict qualifier rule**, because its cost is
refusals rather than wrong commits, and a refusal is visible and recoverable. Write the limitation
down, and treat the decision as provisional until Study 1 shows the refusal rate on genuinely novel
human wording.

## D. Post-hoc, test-informed analyses — not held out

Conditions C–G replay saved readings through later code on a split that has been inspected many
times. They explain engineering history; they are not evidence of generalisation.

| Condition | P-LLM unsafe | wrong commits |
|---|---|---|
| A original code, default policy (**as run, primary**) | 20/300 | 212/646 |
| B original code, recorded policy (policy sensitivity only) | 11/300 | 203/637 |
| C Sprint 1, default | 19/300 | 201/635 |
| D Sprint 1, recorded | 10/300 | 192/626 |
| E Phase 2, default | 9/300 | 177/593 |
| F Phase 2, recorded | 0/300 | 168/584 |
| G Phase 3, recorded (informational) | 0/300 | 165/582 |

**Condition F's and G's 0/300 must never be reported as a safety result.** The code was written
after the failures were read, and the recorded-policy step is a scoring correction on 12 dialogues,
not a safeguard working.

## E. Human studies — awaiting actual annotation

Report: `docs/PHASE4_HUMAN_VALIDATION_READINESS.md`. **Neither study has a single human-written or
human-labelled turn.** They answer different questions and must never be pooled.

A real defect was found and fixed: the Study 2 blind repeats were labelled `R###` against `P###` for
first showings, so an annotator could see which items were repeats — defeating the consistency
check the protocol requires. All items now carry one opaque id space, with the mapping in a private
key file.

New this phase: consent and privacy information, recruitment notes with the role-exclusion rules,
and `scripts/human_audit_agreement.py` (agreement, self-consistency, adjudication queue). It refuses
when sheets are missing **and** when they come back blank, never reads the gold key, and reports
Cohen's κ as `null` rather than 1.0 when a question carries a single label throughout.

Sheets verified against every requirement: no gold, no example or dialogue ids, full prior context,
96 correctly owned repeats, byte-reproducible, partition exactly 360/360/240.

## F. Author decisions outstanding

1. **Title** — the candidate adopts the mentor's conservative title; `docs/RESPONSE_TO_MENTOR.md`
   and both compiled PDFs still disagree.
2. **Author block, order, affiliations, and the unresolved identifier** in
   `var/AUTHOR_CONFIRMATIONS_PRIVATE.md`.
3. **Venue and page limit** — the paper is 10 pages and nothing was cut, because no venue is chosen.
4. **How many correction rounds belong in the main paper**, versus supplementary material.
5. **The strict qualifier rule** — retain or revise; see the development evaluation.
6. **The place-name restriction** — acceptable operationally? It blocks introducing a place whose
   name contains ordinary lower-case words.
7. **Study 2 cell size** — 20 turns per cell misses a 5 % cell-level defect rate about a third of
   the time. Decide before annotation starts.
8. **Default UAV roster** for real deployments, and whether a sensor registry is needed.

## G. Submission and release blockers

Report: `docs/PHASE4_RELEASE_READINESS.md`.

1. **No LICENSE file** (`pyproject.toml` says `Proprietary-Research`), and the **Qwen3-4B licence
   has never been checked**.
2. Neither human study has been run.
3. No venue, so no page limit.
4. Author block unconfirmed.
5. Everything since `77ef1be` is uncommitted; a release should start from a reviewed commit.
6. `docs/ENVIRONMENT_AUDIT.md` is out of date.
7. Privacy: two committed logs contain local filesystem paths. One was already excluded by the
   publication tool; the second (`prefix_llm_nocontext_CRASHED_log.txt`) was added to the exclusion
   list this phase. Everything created in Phases 3–4 scanned clean.

## Deliverables

| File | Contents |
|---|---|
| `docs/PHASE4_BASELINE.md` | repository state, package verification, environment discrepancy |
| `docs/PHASE4_DEV_LLM_EVALUATION.md` | live model run on the development split |
| `docs/PHASE4_ENGINEERING_AUDIT.md` | backup semantics, place names, idempotency, resources, Decision Trace |
| `docs/PHASE4_HUMAN_VALIDATION_READINESS.md` | both studies, blinding fix, new materials |
| `docs/PHASE4_RELEASE_READINESS.md` | reproduction commands, provenance, licence and privacy audit |
| `docs/RELATED_WORK_REVIEW.md` | coverage now agrees with the manuscript |
| `paper/revised_phase4/` | `main.tex`, `main.pdf` (10 pages), `CHANGE_REPORT.md` with a claim-to-evidence table |

## Publication position

Unchanged in substance. The arithmetic is now reproducible end to end, the known defects are
smaller, and the corrections have been measured on data that did not design them. But gold is still
self-generated, no human has written or labelled an evaluation turn, one model and one prompt and
one seed were evaluated, and the test split has been inspected many times. A carefully limited
workshop or work-in-progress submission remains plausible. A full conference research claim does
not, and will not until Study 1 exists.
