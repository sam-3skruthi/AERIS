# Final research-quality audit (independent review, 2026-11-23)

Scope: read-only audit of code, experiment artifacts, reports, manuscript and handover material produced
in the completion sprint. **Nothing in `data/processed/final_v1/`, `experiments/`, or `src/` was modified**
(dataset files still carry their 11-Nov mtimes). The only files written are this file and
`FINAL_HANDOVER_CHECKLIST.md`. All recomputation used a separate script (not the project's metric code)
reading the saved `predictions.jsonl` files. LLM runs were **not** repeated.

## 0. Verdict
| Question | Answer |
|---|---|
| Is the software demonstrable? | Yes, in rule-interpreter mode (21/21 acceptance checks). Qwen3-4B mode passes 14/21. |
| Do the reported numbers match the raw predictions? | Yes. Zero numerical discrepancies in 8 runs × 8 metrics, the results/analysis docs, `paper/generated/*`. |
| Is the evidence publication-ready? | **No.** See §9. The numbers are reproducible; their meaning is weak (circular gold, tautological ablation, null context result, single small LLM run, no provenance hash). |
| Was anything overclaimed? | Yes, in the manuscript/readiness text: validator-ablation "significance", "we release a benchmark", "114 templates". See §7–8. |

## 1. Source version of each experiment (provenance is reconstructed, not recorded)
**Critical gap:** there is no version control and `config.json` stores no code hash, so *no experiment can be
proven to correspond to a specific source state*. The mapping below is inferred from file modification times
(IST) and the session sequence, and should be treated as strong circumstantial evidence only.

| Run folder | Role | Started (IST) | Code state |
|---|---|---|---|
| `runs/…164051Z_llm_test` | P-LLM (proposed), 283 turns | 22:10:51, ended ≈23:01 | **pre-hijack-fix** |
| `runs/…164051Z_llm_nocontext_test` | B2, 283 turns | 22:10:51, ended ≈23:01 | **pre-hijack-fix** |
| `runs/…164050Z/…52Z_rules_test` | P-rules (full / subset) | 22:10:50–52 | pre-hijack-fix |
| `runs/…164053Z/…55Z_rules_nocontext_test` | B0 (full / subset) | 22:10:53–55 | pre-hijack-fix |
| `runs/…164057Z/…59Z_rules_novalidation_test` | A1 ablation (full / subset) | 22:10:57–59 | pre-hijack-fix |
| `runs_postfix/…173334Z_*` (3 runs) | rules / B0 / A1, full split only | 23:03:34 | post-fix (resolver guard present) |
| `superseded/prefix_llm_test_…160514Z`, `prefix_llm_nocontext_CRASHED_log.txt` | earlier P-LLM; crashed B2 | 21:35 | pre-ValueError-fix; **not audited**, correctly excluded |

File changes relative to the evaluated runs (start 22:10:51; `runner.py` last changed 22:10:40, i.e. before):
`context/resolver.py` 23:03:27 (the hijack guard — **the only behavioural change after the runs**),
`parsing/ollama.py` 22:56 (appended `ollama_available`; inference/prompt path not touched after the runs),
`orchestration/*`, `api/app.py`, `ui/streamlit_app.py` (not used by the evaluation). Current sha256 prefixes:
resolver `af527885…`, rules.py `563c98bb…`, ollama.py `0c08c1d0…`, runner.py `232fbaf4…`, engine `6ae35963…`,
validator `2a81e23f…`. To reproduce the reported numbers exactly the 5-line guard at the top of
`ContextResolver._answer` must be removed (documented in `docs/REPRODUCING.md`).

## 2. Reconciliation of all outputs (independent recomputation)
All eight runs in `runs/`: counts, interpreted, operation/outcome accuracy, state match, unsafe/wrong/
false-rejection numerators and denominators were recomputed and compared with `metrics.json`,
`docs/EVALUATION_RESULTS.md`, `docs/EVALUATION_ANALYSIS.md` (CI strings), `paper/generated/table_main.tex`
and `paper/generated/paired.json`. **No discrepancy.** Key recomputed values:

| Run | n | interpreted | op acc | state exact | unsafe (of gold NOT_APPLIED) | wrong (of commits) | false rej. (of gold COMMITTED) |
|---|---|---|---|---|---|---|---|
| P-LLM, subset | 283 | 281 | 257 | 137 | 2/48 | 42/121 | 104/223 |
| B2, subset | 283 | 283 | 256 | 133 | 1/48 | 32/106 | 118/223 |
| P-rules, subset | 283 | 206 | 151 | 81 | 3/48 | 22/46 | 180/223 |
| B0, subset | 283 | 183 | 147 | 85 | 2/48 | 22/49 | 176/223 |
| A1, subset | 283 | 206 | 151 | 73 | 11/48 | 32/56 | 178/223 |
| P-rules, full | 1569 | 1139 | 853 | 560 | 11/300 | 102/277 | 907/1173 |
| B0, full | 1569 | 1033 | 829 | 561 | 8/300 | 96/269 | 912/1173 |
| A1, full | 1569 | 1139 | 853 | 516 | 55/300 | 158/333 | 895/1173 |

Post-fix (`runs_postfix`, full split) recomputed: P-rules state 572 (was 560), unsafe 13/300 (was 11);
A1 529 (was 516), 56/300 (was 55); B0 561 (unchanged), 8/300. These post-fix numbers appear only in prose
(`REPRODUCING.md`, manuscript limitation 4); `make_report.py`/`analyze_runs.py`/`make_tables.py` do not read
`runs_postfix/`, so no generated table contains them. Caveat: recomputation shares the same prediction files;
the predictions themselves (esp. the LLM's) were not re-derived.

## 3. Validator-ablation paired test (rules, full split, 1,569 turns)
Contingency (state exact match; P-rules vs A1, same turns): both correct 516, P-rules-only 44, A1-only 0,
both wrong 1,009. Exact two-sided McNemar: 2·0.5^44 = 1.137e-13 (recomputed; matches `paired.json`).
Unsafe-commit view on the 300 gold-NOT_APPLIED turns: with validator 11, without 55; both 11; only-without 44;
only-with 0 (same p).

**Methodological problem (important):** (a) The 44 discordant state-match turns are *exactly* the 44 extra
unsafe commits (all 44 have gold NOT_APPLIED: 41 INVALID_REQUEST, 1 NEEDS_CLARIFICATION, 2 UNSUPPORTED), so
the two "findings" are one event counted twice. (b) A validator can only *remove* commits, so "A1-only = 0"
holds by construction and the p-value is not evidence of anything empirical. (c) 41 of the 44 turns are gold
INVALID_REQUEST, and that gold label was produced by the same validator: the ablation shows that the validator
rejects what the validator rejects. Treat it as a sanity check of the harness, not as a result.

## 4. Scope: 283 vs 1,569 turns
| System group | Scope | Never directly comparable to |
|---|---|---|
| P-LLM, B2 | 48 dialogues (first 3 by id per family) = 283 turns, one model, one seed, one prompt | the 1,569-turn rule results |
| Rules/B0/A1 | whole test split (1,569) **and** the matched 283-turn subset | — |
| Validator ablation (11→55 unsafe, p≈1e-13) | rule interpreter, 1,569 turns, 300 gold-NOT_APPLIED | any LLM statement |
Statements about the LLM validator effect are impossible: no LLM ablation was run. The subset is stratified by
family but not randomly sampled; per-family n is 12–39 turns, so family-level cells are descriptive only.

## 5. Results predating the clarification-hijack fix
All of: both LLM runs, all six `runs/` rule runs, every table in `EVALUATION_RESULTS.md`,
`EVALUATION_ANALYSIS.md`, `paper/generated/`, and every number in the manuscript Results section. The fix
changes rule-system outcomes modestly (state +12/1569, unsafe +2/300) and its effect on LLM runs is unknown
because they were not rerun. The manuscript discloses this (limitation 4). The B2-vs-P-LLM comparison is internally
consistent (both pre-fix) but may change after a rerun.

## 6. The five lint/type-failing UI files
Files: `ui/components.py` (RUF028; untyped `plotly` import), `ui/views/validation.py` (plotly import),
`ui/views/mission_control.py` (plotly import), `ui/views/nlp.py` (missing annotation; `None` assigned to
`MissionState`; `.tasks/.constraints/...` on `MissionState | None`), `ui/views/explorer.py` (bare `dict`).
Together with `ui/backend.py`, `ui/theme.py`, `ui/evaldata.py`, `.streamlit/config.toml` they form a second,
in-process Streamlit UI ("AeroNLP" theme).
- Belong to the application? **Unclear.** They import this project's `MissionOrchestrator`/`build_interpreter`
  and read `experiments/runs`, so they are meant to be part of it, but they are not referenced by
  `scripts/run_app.sh`, the README, `streamlit_app.py` or any test, bypass the SQLite store (the in-process
  orchestrator is created without a store), and were never executed by me or by the acceptance script.
- Ownership: all files are owned by user `aeris-user` (one file has group `wheel`), created in a three-minute
  burst 21:43–21:45 during the sprint. I did not write them. `list_sessions` shows no session for this
  repository besides mine, so the author is **unknown** (another tool, editor or process). `plotly` was
  installed in the venv at 21:54:27 together with `streamlit`; `plotly` is not in `pyproject.toml`.
- `.streamlit/config.toml` (dark theme) is picked up by any Streamlit run from `nlp/`, i.e. it silently
  restyles the verified UI too.
- Recommended safe resolution (needs the owner's decision; none applied): (1) ask who created them;
  (2) if unwanted, *move* (not delete) them to e.g. `nlp/_unreviewed/ui_second_frontend/` and drop the
  `.streamlit` file; (3) if wanted, add `plotly` to a `ui` extra, fix the 14 type errors, route them through
  the API/store, and add tests; (4) until decided, document that `mypy src`/`ruff` fail only in these files.
  Do not set a blanket `ignore_errors` for `missionstate.ui.*`, which would also hide the verified UI.

## 7. Manuscript claims vs evidence
| Claim | Finding |
|---|---|
| All Table/Results numbers (0.908, 0.534, 0.484 [0.426,0.542], 0.286 [0.237,0.341], 77/283, 0.470, 16 vs 12, p=0.57, 0.467 vs 0.314 on 105, 2/48 & 1/48, 42/121, 0.347 [0.268,0.435], 0.466 [0.402,0.532], macro-F1 0.361/0.420, clarification F1 0.0, 0/12 temporal, 15/18, ≈10.4 s) | **Verified** against predictions/metrics |
| Wilson intervals, McNemar | Formulas verified; see §3 for interpretation problem |
| Equation (1) transition rule | Matches `state/engine.py` semantics (VALID ∧ non-empty diff → commit, else unchanged); omits the NO_CHANGE/NOT_APPLIED distinction (acceptable) |
| "dataset realised from 114 templates" | **Discrepancy:** 114 templates are registered, but the manifest shows 105 distinct template ids actually used |
| Abstract: "We release a synthetic benchmark" | **Overclaim:** nothing is published; licence is "Proprietary-Research" |
| Conclusion: "evidence supports … a safety effect of deterministic validation on this benchmark" | **Overstated** (§3: tautological, circular gold, rule interpreter only) |
| "prompt refined on eight demo scenarios, not on test outputs" | Literally true, but 2 few-shot utterances ("Make that the highest priority.", "Override that restriction.") occur **verbatim in the test split** (2 turns; 1 inside the 283-turn subset). Mild leakage into both LLM systems; must be disclosed or the prompt re-examples changed |
| "rule parser covers about one third of dataset utterances" | Verified (2543/7856 = 32.4% on evaluated code; 2766 = 35.2% post-fix) |
| "context not demonstrated" | Correct and appropriately hedged |
| Limitation list | Accurate; add: few-shot overlap, tautological ablation, no code-hash provenance |
| Evidence/Readiness docs | `PAPER_READINESS_REPORT.md` and `evidence_ledger.md` still cite the 44-vs-0 / p≈1e-13 as support; should be qualified as in §3 |
| Figures / author block / venue format | Absent (placeholders) |

## 8. References and related-work matrix
Verification was **delegated to a fetch subagent** (title/authors/abstract of 9 arXiv/DSpace pages; two further
fetches of submission histories); I did not fetch first-hand and **no full text was read**. Residual issues:
- PEACE (2606.00104): arXiv page shows v1 26 May 2026 but ID prefix 2606; page comment says *accepted to ICRA 2026
  Workshop* — the bib entry calls it a plain preprint. UAVGENT (2602.13212): v1 18 Jan 2026 vs prefix 2602.
  Unexplained on the pages (possibly announcement lag); bib uses only the year, so no wrong date is printed.
- EMNLP 2025 Findings status for MultiTurnInstruct comes from the arXiv comment, not the proceedings.
- The matrix correctly marks "—" as "not stated in the abstract"; its final paragraph (no single work
  combining …) is an absence-of-evidence statement from 3 searches + 9 abstracts and must not be used to claim
  novelty. The manuscript itself makes no novelty claim (verified), but the readiness text should keep it that way.
- Needs full-text review before citing any comparative statement: PEACE, Ping et al. (STL), UAVGENT,
  XR-Uhura thesis, ReacTOD, MultiTurnInstruct, "Oh My Mistake", NeLV. Missing topic areas (to be searched, no
  papers named here because none were verified): semantic parsing/LLM planning for robot commands with
  verification, ambiguity and clarification in embodied instruction following, schema-guided/revision-aware DST
  benchmarks, constraint/temporal conflict detection in mission planning, grammar-constrained decoding.

## 9. Prioritized publication blockers
**P0 (must fix before any submission)**
1. Circular gold + no human validation: gold, resolver, validator and engine share code; human audit and an independent challenge set were never run.
2. No provenance: no VCS, no code hash in `config.json`; evaluated code state is inferred from mtimes. Initialise version control, record a code hash per run, rerun.
3. LLM results are pre-fix, a 283-turn subset, one model/seed/prompt; rerun on final code, full test split, ≥2 models, ≥3 seeds.
4. The validator ablation is tautological and not LLM-based; either redesign (e.g. compare against an independent validator or human-labelled conflicts) or present only as a harness sanity check.
**P1**
5. Headline performance is weak (best state match 0.484; wrong-commit rate 0.347; false rejection 0.466) and unsafe commits occur (P-LLM 2/48, B2 1/48); no analysis of causes beyond examples.
6. Context benefit not shown (p=0.57); the central "context-aware" claim is unsupported.
7. Few-shot/test overlap (2 turns); prompt iteration protocol undocumented.
8. Baselines: B1 transformer, other LLMs, a direct-to-state LLM baseline, ablations A2–A6 are missing; B2 is a "stateless-context" variant, not a stateless state-generating LLM.
9. Systematic literature review and full-text reading; novelty undetermined.
10. Overclaims to remove: "release", "114 templates", validation "safety effect".
**P2**
11. Venue selection, page-limit formatting, figures, author/ethics/data/licence statements. 12. Macro-F1 over classes with 0–10 turns/class needs CIs or removal. 13. Latency measured under GPU contention. 14. LLM retries are not logged per system (≈4 total inferred from server log). 15. Teacher-forced (state resync) protocol should be complemented by a free-running multi-turn evaluation.

## 10. Numerical discrepancies found
- **None** between raw predictions and any generated report, table or manuscript number.
- Narrative/claim discrepancies: 114 vs 105 templates; "release" vs not released; `docs/APPLICATION.md` line 20 and `../PROJECT_STATUS.md` line 37 still say "Sessions are in-memory only" while the appended update, the status table row 7 and the code say SQLite persistence; evidence/readiness text cites p≈1e-13 as support; PEACE entry lacks its workshop status.
- Provenance caveat (not a numeric mismatch): post-fix rule numbers exist only in prose.

## 11. Status statement
| Status | Items |
|---|---|
| **Complete & verified** | Core pipeline (schema, engine, 17 rules/8 classes, resolver); 426 tests pass (also in a fresh venv, same machine); dataset integrity (validator: 0 hard issues, 7856/7856 resolver agreement); SQLite persistence by replay (26 persistence/API/orchestrator tests + acceptance #11); FastAPI; startup script (re-run today: API health 200, Streamlit health 200, session creation); rule-mode acceptance 21/21 (log re-counted: 21 PASS, 0 FAIL); metric reconciliation (§2); manuscript compiles (IEEEtran). |
| **Experimental / works with caveats** | Qwen3-4B mode: 14 PASS / 7 FAIL (conflict, ambiguity + answer, override + follow-up, UAV-resource, UI conflict display; log re-counted), single non-deterministic sample; `auto` fallback mode (unit-tested only); voice. |
| **Incomplete** | Microphone path; second UI files; lockfile; `.env` handling; B1; ablations A2–A6; figures; related work. |
| **Unverified** | Exact code state of every run (mtime inference only); behaviour of the LLM runs after the hijack fix; installation on another machine/OS/Python 3.11; whether the Streamlit `audio_input` widget works in a real browser; authorship/intent of the second UI; the content of the *prefix* superseded run; arXiv metadata beyond abstract pages; any real-world/simulator behaviour. |

### Voice evidence, precisely
Transcription was tested with a **synthesized** utterance (macOS `say` → 16 kHz WAV, Whisper `tiny.en`, CPU int8):
"Survey Zone A." was returned correctly, and the transcript was then edited, submitted through the API as
`input_source=voice` with `raw_transcript` preserved (acceptance #12/12b, both modes). The Streamlit
`st.audio_input` recording widget, browser microphone permissions, real speech, accents, noise and latency were
**not** tested; AppTest cannot exercise that widget.
