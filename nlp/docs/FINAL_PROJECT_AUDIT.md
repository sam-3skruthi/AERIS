# Final project audit

Verdicts are given separately for software, research and publication, because they differ sharply.
Classification: **PASS** (verified here), **PARTIAL** (works with a stated gap), **FAIL** (does not
meet the requirement), **NOT TESTED**.

## A. Software handover readiness — **PASS, with Qwen3-4B marked experimental**

| Requirement | Status | Evidence |
|---|---|---|
| Installs from a clean environment | **NOT TESTED** | two `uv sync --locked` attempts into fresh venvs failed on DNS/network errors mid-download, not on the lockfile; `uv lock --check` passes |
| Launches with documented commands | PASS | `scripts/run_app.sh` started on alternate ports: API `/health` 200, Streamlit `/_stcore/health` 200, session created |
| API works | PASS | `tests/integration/test_api.py` (7 tests) |
| Streamlit UI works | PASS | 10 UI integration tests against a live API subprocess; real-browser inspection; `docs/screenshots/` (6 PNGs) |
| All six AERIS destinations work | PASS | `test_all_six_destinations_render_real_data`; acceptance check 13d |
| Command processing uses the real backend | PASS | UI has no mission logic; every change is `POST /instructions` |
| Deterministic, auditable state changes | PASS | engine is the only state constructor (statically enforced); every turn recorded with diff and provenance |
| Ambiguity/conflict never silently commit | **FAIL on model input** | the validator's rejections are never committed (rule-mode acceptance and regression tests pass), but misread or mis-grounded instructions did commit: 20/300 gold-unapplied turns as run (11 post hoc), and four prohibitions became tasks (`docs/NEGATION_ANALYSIS.md`) |
| State and history persist across restart | PASS | API process restarted on the same DB in acceptance #11/11b/11c and `test_session_resumes_after_api_restart` |
| Voice workflow documented evidence | PARTIAL | synthesized-audio round trip verified; **microphone untested** (manual script provided) |
| Backend regression tests pass | PASS | 503 passed, 9 expected failures (known negation defect) |
| Frontend integration tests pass | PASS | 10 tests |
| Dependencies and provenance recorded | PASS | `uv lock --check` passes; per-run git commit + source hash |
| Documentation matches implementation | PASS | stale "in-memory only" lines corrected; README rewritten |
| Known limitations explicit | PASS | `docs/KNOWN_LIMITATIONS.md` |
| Qwen3-4B passes the same acceptance as rules | **FAIL** | 14/21 vs 21/21; documented as experimental, rule mode is the reference path |

## B. Research validation readiness — **FAIL (by design of the evidence, not of the software)**

| Requirement | Status | Evidence |
|---|---|---|
| Independent (non-circular) gold labels | **FAIL** | gold is produced by the system's own resolver/validator/engine |
| Human-authored test set | **FAIL — infrastructure only** | `independent/` complete; zero turns collected |
| Human annotation + IAA | **FAIL — not started** | agreement code written and unit-tested; no annotators |
| Independent challenge set | **FAIL — not created** | protocol specifies it |
| Final-code experiments with provenance | PASS | `runs_final` carry git commit `013ea82`, clean tree, src hash, prompt hash |
| Leakage-free prompt | PASS | prompt v2: 0 exact overlaps with any split (`docs/PROMPT_LEAKAGE_AUDIT.md`) |
| Full test split for LLM systems | **PASS** | both systems 1,569/1,569 turns, completeness-checked, independently verified (`docs/METRIC_VERIFICATION_FULLSPLIT.md`) |
| Second model / multiple seeds | **NOT TESTED** | one 4B model, one seed; temperature 0 makes seeds near-uninformative |
| B1 whole-state baseline | COMPLETE (283 turns), verified | 0.163 state match, below the 0.212 copy-input floor; uncontrolled comparison; `docs/B1_EVALUATION_REPORT.md` |
| Pre-declared context analysis | PASS (internal record only) | primary endpoint succeeds on the full split (+0.090, Holm p=0.003); overall state match not significantly different (p=0.165). All six subsets and the nested underpowered analysis reported. Not an external registration |
| Paired unsafe-commit analysis and case audit | COMPLETE (post hoc) | 20 vs 2 of 300 as run (p=1.2e-4); 11 vs 2 under the recorded validator policy (p=0.022); all 22 traced, replay 0 mismatches; one reviewer |
| Evaluation harness correctness | **FAIL** | runner ignores per-dialogue validator policy (12/252 test dialogues; 9 P-LLM turns). Disclosed, not fixed |
| Statistics verified independently | PASS | recomputed from raw predictions; Wilson CI unit-tested |
| Scopes kept separate | PASS | 283-turn vs 1,569-turn never pooled |
| Error analysis with evidence-based attribution | PASS | `docs/ERROR_ANALYSIS.md` |
| Meaningful (non-circular) validator ablation | **FAIL — designed, not run** | needs human-adjudicated labels |

## C. IEEE publication readiness — **FAIL (not submittable yet)**

| Requirement | Status | Evidence |
|---|---|---|
| Manuscript compiles in IEEE format | PASS | `paper/AERIS_manuscript_final.pdf`, 7 pages, no overfull boxes or undefined references |
| Every metric traceable to a saved output | PASS | tables generated by script from `predictions.jsonl` |
| Citations verified against publisher records | PASS | field-by-field; ReacTOD and PEACE corrected |
| Full-text related work | PARTIAL | 4 of 9 in full text; review not systematic |
| Abstract matches results | PASS | states the endpoint result, the null overall difference, the paired unsafe result and the harness defect |
| Claims supported | PASS | combination claimed, not novelty; no safety/flight/swarm claims |
| Human validation reported as complete | PASS (correctly says pending) | — |
| Author block, identifiers, affiliations | **FAIL — unresolved** | two conflicting identifiers (withheld) flagged for the authors |
| Repository URL + commit | **FAIL — none asserted** | no accessible public repository |
| Figures | **FAIL — none** | tables only |
| Venue selected, page limit checked | **NOT TESTED** | no target venue |
| Headline results strong enough | **FAIL** | best state agreement 0.516 as run; false-rejection 0.466; clarification F1 0.007; context improves targeted subsets but not overall state match significantly, and has more unsafe commits |

## What would change each verdict
- **Software → unconditional PASS:** complete a clean-environment install on a second machine; run the manual microphone test.
- **Research → PASS** would require: an adjudicated human-authored set; a completed and verified whole-state baseline; a second model; a non-circular ablation. (Full-split runs are done.)
- **Publication → submittable:** all of the research items, plus author/repository confirmation, figures, a systematic review, and — most importantly — results strong enough to be worth reporting, or an honest reframing as a negative/infrastructure result.

## Honest summary
The software is a genuine, tested research prototype that does what it says and refuses to guess. The
research evidence is internally consistent but not yet independently valid: every number compares the
system against labels its own components produced. The paper is an accurate description of that
situation, which is exactly why it is not yet publishable as a positive result.
