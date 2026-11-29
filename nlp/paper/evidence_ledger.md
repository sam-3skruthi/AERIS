# Evidence ledger (every claim in the manuscript → artifact that supports it)

| Claim | Evidence (file) | Status |
|---|---|---|
| 17 rules / 8 conflict classes | `src/missionstate/validation/rules/__init__.py` (`DEFAULT_RULES`); `tests/unit/test_validation_rules.py` | verified (code + tests) |
| Dataset 1,260 dialogues / 7,856 turns / 756-252-252 | `data/processed/final_v1/manifest.json`; `scripts/validate_dataset.py` run 2026-11-23: 0 hard issues | verified |
| Gold from project's own pipeline | `docs/DATASET.md`, `dataset/steps.py` (`gold_request`), `dataset/validate.py` | verified (code reading) |
| Rule interpreter covers ~1/3 of dataset text | `validate_dataset.py`: text replay 2543/7856 | verified |
| LLM run settings | `experiments/runs/20261123T164051Z_llm_test/config.json` (model qwen3:4b, digest 359d7dd4…, temp 0, seed 20260922, think false, JSON-schema format, 2 attempts) | verified |
| P-LLM and B2 identical except context | same config.llm, same dialogue ids/order/utterances/gold (checked 2026-11-23, see `experimental_results.md`) | verified |
| All results in §Results | `experiments/runs/*/predictions.jsonl`, `metrics.json`; tables via `paper/make_tables.py`; `docs/EVALUATION_ANALYSIS.md` | verified (computed) |
| Validator reduces unsafe commits (rules) | A1 run vs P-rules run, whole split: 55/300 vs 11/300; McNemar discordant 44 vs 0 | verified for rule interpreter only |
| Context benefit | P-LLM vs B2: discordant 16 vs 12, p=0.57 | **not demonstrated** |
| Human validation | none: `docs/HUMAN_AUDIT_PROTOCOL.md` only | **not done** |
| Independent challenge set | none | **not done** |
| Transformer baseline B1 | none | **not run** |
| UAV flight / simulator validation | none | **not done / out of scope** |
| Novelty | `related_work_matrix.md` (9 abstracts read, 3 searches) | **unproven** |
| Application correctness (rules mode) | `scripts/acceptance_test.py` 21/21 on 2026-11-23 (`docs/ACCEPTANCE_REPORT.md`) | verified |
| Application with Qwen3-4B | same script with `--interpreter ollama`: several checks FAIL (see report) | partially verified |
