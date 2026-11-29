# Reproducing the dataset checks and experiments

Everything below runs from `nlp/` with the project venv (`.venv/bin/python`). Nothing here regenerates or edits data.

## 1. Frozen dataset
`data/processed/final_v1` is frozen (generator 0.7, seed 20260922). Verify (read-only; prints a report):
```bash
.venv/bin/python scripts/validate_dataset.py --data data/processed/final_v1     # expect: hard-check issues 0, resolver agreement 7856/7856
.venv/bin/python scripts/inventory_experiments.py                               # writes docs/EXPERIMENT_PROVENANCE_INVENTORY.md (sha256 of every dataset file)
```
Do **not** run `scripts/generate_dataset.py` against `final_v1`. Gold labels come from this project's own resolver/validator/engine (see `docs/RESEARCH_VALIDATION_STATUS.md`).

## 2. Prompt-leakage audit
```bash
.venv/bin/python scripts/audit_prompt_leakage.py --out docs/PROMPT_LEAKAGE_AUDIT.md
```
Prompt **v1** (used by the 2026-11-23 historical LLM runs) has 2 few-shot utterances that occur verbatim in the test split. Prompt **v2** (default for new runs and the application) has none (exit code 1 if it ever does).

## 3. Run evaluations (each run creates a new folder; use `--out` so historical folders are never touched)
```bash
.venv/bin/python scripts/run_eval.py --system rules              --split test                  --out experiments/runs_final   # full 1,569 turns
.venv/bin/python scripts/run_eval.py --system rules_nocontext    --split test --per-family 3  --out experiments/runs_final   # 283-turn subset
.venv/bin/python scripts/run_eval.py --system rules_novalidation --split test                  --out experiments/runs_final
# LLM (needs Ollama + qwen3:4b; ≈45-60 min per 283-turn run, two runs in parallel share one GPU)
MISSIONSTATE_OLLAMA_MODEL=qwen3:4b .venv/bin/python scripts/run_eval.py --system llm           --split test --per-family 3 --prompt v2 --out experiments/runs_final
MISSIONSTATE_OLLAMA_MODEL=qwen3:4b .venv/bin/python scripts/run_eval.py --system llm_nocontext --split test --per-family 3 --prompt v2 --out experiments/runs_final
.venv/bin/python scripts/make_report.py   --runs experiments/runs_final --out docs/EVALUATION_FINAL_RESULTS.md
.venv/bin/python scripts/analyze_runs.py  --runs experiments/runs_final --out docs/EVALUATION_FINAL_ANALYSIS.md
```
Systems: `rules` = P-rules; `rules_nocontext` = B0; `rules_novalidation` = ablation A1 (harness sanity check only); `llm` = P-LLM (proposed); `llm_nocontext` = B2 (same model; interpreter and resolver see no history/salience/pending question). `--model`, `--seed`, `--prompt` select the LLM configuration. B1 (transformer) and ablations A2–A6 were **not run**.
The evaluation resolver is deliberately the dataset-gold policy (`ContextResolver(strict_salience=False)`); the application uses strict mode.

## 4. What each run records
`config.json`: model name + digest, provider, temperature 0, seed, `num_predict`, JSON-schema decoding, think=false, max attempts, **prompt version and sha256**, dataset/manifest/split sha256, protocol, platform, and `source` = **git commit, dirty flag, content hash of `src/`** (captured *before* the run). `predictions.jsonl` additionally stores, per LLM turn, `attempts` and the last `raw_output`. `metrics.json` summarises `llm_attempts` (turns with retry).

## 5. Run classes and what they mean (do not mix them)
| Folder | Meaning | Source provenance |
|---|---|---|
| `experiments/runs/` | 2026-11-23 historical runs (LLM prompt **v1**, before the clarification-hijack fix) | INFERRED only (no VCS then) |
| `experiments/runs_postfix/` | rule-system reruns after that fix | INFERRED only |
| `experiments/runs_final/` | reruns at git `013ea82` (clean tree), prompt **v2** for LLM runs | **KNOWN** (commit + src hash in each config) |
| `experiments/superseded/` | earlier P-LLM run and a crashed B2 log | kept for transparency, not used |
Scopes differ and must never be pooled: LLM runs = 283 turns (48 dialogues, 3 per family); rule runs and the validator ablation = 1,569 turns (whole test split), plus matched 283-turn subsets.
`013ea82` predates two later behaviour changes that do not touch the evaluation resolver path except as stated: (i) strict-mode-only clarification guard (application only, `f5b192a`); (ii) a fix so a UAV's metadata no longer leaks into task parameters (`c0371f8`). The exposure of the final LLM runs to (ii) is quantified in `docs/FINAL_PROJECT_COMPLETION_REPORT.md`.

## 6. Reproducing a specific historical number
Historical (`runs/`) numbers need the pre-fix resolver (remove the guard at the top of `ContextResolver._answer` marked "unresolved-reference question"); their code state cannot be proven, only inferred (`FINAL_RESEARCH_AUDIT.md` §1).

## 7. Caveats
Gold is internal (not human-validated); LLM runs are a stratified subset, one model, one seed, one prompt; Ollama outputs at temperature 0 are not guaranteed bit-identical across hardware; LLM latency is measured under GPU contention when runs overlap.

## 8. Reproducing from a clean checkout (exact sequence)
```bash
git clone <repo-url> drone && cd drone/nlp     # no public repo exists yet; use the local checkout
git checkout <commit>                           # the commit recorded in each run's config.source
uv venv && uv sync --locked --extra dev --extra api --extra ui --extra llm --extra speech
.venv/bin/python -m pytest -q                   # expect: all tests pass
.venv/bin/python -m ruff check . && .venv/bin/python -m mypy src
.venv/bin/python scripts/validate_dataset.py --data data/processed/final_v1   # 0 hard issues
```
Then, to re-verify the shipped evidence without re-running any model:
```bash
# completeness + manifest for every run (exit 0 only if complete and consistent)
for r in experiments/runs_final/*/; do .venv/bin/python scripts/verify_run.py --run "$r" --manifest "$r/manifest.json"; done
# independent recomputation of every metric, cross-checked against the reports and the LaTeX table
.venv/bin/python scripts/verify_metrics.py --runs experiments/runs_final \
    --out docs/METRIC_VERIFICATION.md \
    --cross-check docs/EVALUATION_FINAL_RESULTS.md docs/EVALUATION_FINAL_ANALYSIS.md paper/generated/table_main.tex
# contributor materials contain no dataset leakage
.venv/bin/python scripts/verify_elicitation_blinding.py --out docs/ELICITATION_BLINDING_CHECK.md
# rebuild the manuscript tables and PDF
.venv/bin/python paper/make_tables.py --runs experiments/runs_final --out paper/generated
cd paper && tectonic -X compile manuscript.tex --outdir build
```
Re-running the **model** experiments additionally needs Ollama with `qwen3:4b`; expect roughly
7–9 hours for both full-split systems on one consumer GPU. Ollama output at temperature 0 is not
guaranteed bit-identical across hardware, so model-dependent numbers may move slightly; everything
above is deterministic and should reproduce exactly.
