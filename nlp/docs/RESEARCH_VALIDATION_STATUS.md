# Research validation status (honest)

**RESEARCH-VALIDATION-COMPLETE: NO.** Software tests and internal agreement are not independent research validation.

## 1. Dataset preservation
`data/processed/final_v1` untouched (hashes: `docs/EXPERIMENT_PROVENANCE_INVENTORY.md`). No contamination of the *dataset* was found, so no corrected dataset version was derived. The confirmed contamination was in the **LLM prompt** (below), fixed by a new prompt version, not by changing data.

## 2. Few-shot leakage
`scripts/audit_prompt_leakage.py` → `docs/PROMPT_LEAKAGE_AUDIT.md`. Prompt v1: "Make that the highest priority." (train 5 / dev 2 / test 1 turns) and "Override that restriction." (train 20 / dev 7 / test 1) occur verbatim; one test occurrence of these two is inside the 283-turn subset. Prompt v2: 0 exact overlaps with train/dev/test. Historical LLM results (prompt v1) stay as they are and are labelled historical; `experiments/runs_final` LLM runs use v2. Template-level similarity to the test split is expected (in-distribution examples) and is reported separately by the audit, not counted as leakage.

## 3. Circular gold labels (explicit)
Gold request, verdict, conflicts, transition and states are produced by running this project's own context resolver, validator and engine on structured scenarios (`dataset/steps.py`, `dataset/gold.py`). The evaluated "proposed system" contains those same components. Therefore: agreement with gold on the deterministic path is **internal consistency**, a mistake shared by gold and system is invisible, and utterances are template-realised (114 templates registered, 105 used), easier than real operator speech. The only semantic check that can break this circularity is human annotation (§5) and an independent challenge set (§6) — both pending.

## 4. Validator ablation: reassessment
- The existing ablation (A1: rule pipeline with the validator removed; 11→55 unsafe commits of 300, 44 vs 0 discordant turns, p≈1e-13) is **not evidence that validation improves safety in general**: removing a validator can only add commits ("A1-only correct = 0" by construction), the 44 state-match and 44 unsafe-commit discordances are the same events, and 41/44 are gold INVALID_REQUEST turns whose label was produced by that same validator. It is retained **only as a harness sanity check** (the plumbing removes what it should remove).
- New, independent of any safety claim: `scripts/rule_leave_one_out.py` → `docs/VALIDATOR_RULE_COVERAGE.md`. Through the rule interpreter on the test split only **4 of the 17 rules change any outcome** (`avoid_zone` 37 turns, `duplicate_task` 9, `no_fly_window` 4, `dependency_on_inactive_task` 2); the other 13 are never triggered by what the rule grammar can express. So the benchmark-through-rules exercises a small part of the validator; most rules are covered only by unit tests (`tests/unit/test_validation_rules.py`, 35 tests) and by the LLM path, which was not ablated.
- A **meaningful independent ablation** requires: (a) conflict cases authored and labelled by people who did not write the validator, (b) per-rule precision/recall against those labels, (c) preferably a second, independently written validator for differential testing. Design only; not run. Needs human experts (§6).

## 5. Human validation (pending — package ready)
- Protocol (unchanged): `docs/HUMAN_AUDIT_PROTOCOL.md` (960 sampled turns, two annotators, shared set, repeats, calibration, adjudication, IAA).
- New this mission: `human_audit/annotation_workbook.csv` (960 blind rows: history before the turn, utterance, empty Q1–Q9 / independent-interpretation / notes / annotator columns) and `human_audit/gold_key.csv` (gold labels — **keep away from annotators**), generated read-only by `scripts/export_annotation_workbook.py` from the same seed-0 sample as `human_audit_sheet.md`. The export does **not** implement the protocol's Set A/B/Shared assignment, blind repeats, attention checks or calibration; those follow the protocol document.
- **No annotation, reviewer or agreement statistic exists.** Dependencies: ≥2 qualified annotators, ~8–11 h each (protocol estimate), an adjudicator.

## 6. Independent challenge set (pending — framework only)
Required properties: dialogues **authored by domain experts** (not generated from the templates, not LLM paraphrases of them), including genuinely ambiguous references, multi-constraint conflicts, temporal/dependency language and out-of-ontology requests; labels (operation, verdict, conflict types, resulting state) assigned by ≥2 experts with adjudication; frozen and hashed before any system is run. Evaluation reuses `scripts/run_eval.py` once a loader for the challenge file format is added (same per-turn protocol). Nothing was created or labelled in this mission; an internally generated set must not be called independent.

## 7. Evaluation repair status
| Item | Status |
|---|---|
| Final code revision recorded per run (git + src hash) | done for `runs_final` (`013ea82`) |
| Leakage-free prompt | done (v2); LLM reruns with v2 on the 283-turn subset — see completion report for outcome |
| Full test split for LLM | **not done** (≈1,569 turns ≈ 4–5 h per system on this machine) |
| Additional model / additional seeds | **not done** (temperature 0 makes seeds uninformative; `qwen3:14b` is installed but ≈3× slower; no run made) |
| Raw output and retry logging | implemented (attempts, last raw output per LLM turn) |
| Denominators kept separate | yes (283-turn LLM, 1,569-turn rules/ablation); never pooled |
| Context benefit | not demonstrated in the historical comparison (p=0.57); see completion report for the final runs |
