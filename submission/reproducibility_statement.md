# Reproducibility statement

All values below are from run configurations and manifests.

## Dataset
`mission-dialogue/v2`, generator `dataset-generator/0.7`, seed 20260922, 1,260 dialogues / 7,856 turns,
split 756/252/252 (test 1,569 turns).
SHA-256: `dialogues.jsonl` `3ef08ff11ae70dcc1f03747fe1a0470b0f2fb97b891a39f9f853b6edfc269eef`;
`splits/test.jsonl` `f629d4cdf803f0360adbcf21989a07afd9b28c089654d12727f536fc4d470b42`;
`manifest.json` `7cc8d854d1e73dba6d4476b5ee282c55e4c87d9c5906066c0c46f5dc972c3d3b`.
On 2026-11-26 regeneration into a new folder was byte-identical for `dialogues.jsonl` and the three splits.

## Model
Ollama `qwen3:4b`, digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`,
temperature 0, seed 20260922, thinking off, JSON-schema-constrained output, at most 2 attempts.

| | P-LLM and B2 | B1 |
|---|---|---|
| prompt | v2, `482cc7e8d803dc08210ae95130dac25d371df7303e756259dd3b0b436680599c` | whole-state prompt, `b5a9b6574053487736271c4b440417f8749081feefe631dbb9a05c1408d7f659` |
| output schema | TurnSemantic | MissionState |
| num_predict / num_ctx / timeout | 700 / server default / 120 s | 3000 / 8192 / 900 s |
| code commit | `223392005ae37033c0919fa36d304d27f1125d86` (clean) | `c3f57c9280ed62c780ec35052a73caabc335cfb3` (clean) |
| source-tree SHA-256 | `e682fdd03abf9b09d671beb1c75bc6e138f2668da83ed97e70c1884f4bd7b0e8` | `5f90a444aebe99287b96c04c18d63a61a16b1d04630d4ec25ec505fb12973524` |
| scope | 252 dialogues / 1,569 turns each | 48 dialogues / 283 turns |
| platform | Python 3.12.15, macOS 26.6 arm64 | same |

Rule systems: `nlp/experiments/runs_final/`, commit `013ea825ff017da576d5e3c1b7604529cde075b7`.
These commit hashes refer to the **original** repository history.

## Saved predictions (under `nlp/experiments/`)
- `runs_fullsplit/20261125T154024Z_llm_test/` (P-LLM)
- `runs_fullsplit/20261125T154025Z_llm_nocontext_test/` (B2)
- `runs_b1/20261126T050006Z_b1_wholestate_test/` (B1)
- `runs_final/` (rule systems, 283-turn model runs)

## Procedure
Per turn; mission state reset to the gold state after every turn. Model run command (from `nlp/`, at the
recorded commit, into a new output folder):
```bash
.venv/bin/python scripts/run_eval.py --system llm --split test --prompt v2 --out <new-dir>
.venv/bin/python scripts/run_eval.py --system llm_nocontext --split test --prompt v2 --out <new-dir>
.venv/bin/python scripts/run_b1_baseline.py --split test --per-family 3 --timeout 900 --out <new-dir>
```
## Recomputation without a model
```bash
.venv/bin/python scripts/verify_metrics.py --runs experiments/runs_fullsplit --out <report.md>
.venv/bin/python analysis/safety_replay.py --out analysis/out
.venv/bin/python analysis/policy_sensitivity.py --systems llm llm_nocontext rules rules_nocontext rules_novalidation --out analysis/out
.venv/bin/python analysis/paired_safety.py --out analysis/out
.venv/bin/python analysis/case_audit.py
.venv/bin/python analysis/unsafe_root_cause_check.py
.venv/bin/python analysis/negation_exposure.py
.venv/bin/python analysis/verify_b1.py --b1 experiments/runs_b1/20261126T050006Z_b1_wholestate_test --out docs/B1_EVALUATION_REPORT.md
.venv/bin/python scripts/verify_manuscript_claims.py --runs experiments/runs_fullsplit experiments/runs_final --manuscript paper/manuscript.tex --out docs/MANUSCRIPT_CLAIM_CHECK.md
.venv/bin/python analysis/check_manuscript_numbers.py
```
## Limits of reproduction
- Full model runs were **not** repeated. B1 inference was spot-checked: 14/14 raw outputs identical on
  the same machine. No cross-hardware or clean-machine reproduction was done.
- Recorded latencies depend on hardware and load (the two full-split runs ran concurrently).
- Replay and analysis reruns differ only in timing fields.
