# AERIS — Autonomous Swarm Mission Operations (`nlp/`)

Research prototype for **context-aware natural-language mission revision** (project topic:
*Context-Aware Natural Language Mission Updating and Conflict Resolution for Autonomous UAV Swarms*).

> **Read this first.** Missions are symbolic. This is **not** flight control, path planning, obstacle
> avoidance, computer vision, multi-agent reinforcement learning or a UAV deployment. The evaluated code
> has **known safety-relevant defects** (it can turn "do not enter" into a task). Do not use it for any
> real operation. Evaluation uses synthetic data whose labels come from this project's own code.

## 1. Purpose and scope
An operator revises a mission over several turns. The system keeps an explicit, typed, versioned mission
state, and either commits an update or leaves the state unchanged with a clarification, a conflict
report or an "unsupported" reply. The research question is whether that design, with dialogue context,
applies revisions correctly and flags contradictions and ambiguity.

## 2. Architecture and boundaries
```
text / confirmed voice transcript
  → semantic interpreter   rule grammar (default) | Qwen3-4B via Ollama (experimental)   [only model inference]
  → context/reference resolver → UpdateRequest                                            [deterministic]
  → validator (17 rules, 8 conflict classes) → state engine                               [deterministic]
  → new immutable mission-state version  OR  unchanged state + clarification / rejection
  → persisted history (SQLite) → FastAPI → Streamlit UI
```
The model never writes state directly; it produces a structured reading. **Its reading still determines
what the deterministic code is asked to do**, so a wrong reading can produce a wrong commit. The module
ends at the mission-state contract (`mission-state/v1`).

| Path | Content |
|---|---|
| `src/missionstate/` | `schema`, `state`, `validation`, `context`, `parsing`, `dataset`, `evaluation`, `orchestration`, `api`, `ui` |
| `tests/` | unit, integration, regression, acceptance |
| `scripts/` | dataset, evaluation and verification tools |
| `analysis/` | read-only post-hoc safety analyses and their outputs |
| `data/` | frozen dataset and historical pilots |
| `experiments/` | saved runs (historical runs are kept and labelled) |
| `paper/` | manuscript source and PDF (the packaged copy is in `../submission/`) |

`src/missionstate/ui/{components,backend,theme,evaldata}.py` and `ui/views/` are an unused second UI of
**unknown authorship**, excluded from lint and type checks. Resolve ownership before redistributing.

## 3. Requirements and installation
Python ≥ 3.11 (evaluated with 3.12.15 on macOS arm64) and [uv](https://docs.astral.sh/uv/).
```bash
cd nlp
uv venv
uv sync --locked --extra dev --extra api --extra ui --extra llm --extra speech
```
`uv lock --check` passes. **A clean install on a second machine has not been completed**: earlier
attempts into fresh environments failed on network errors during download. Other operating systems are
untested.

## 4. Environment configuration
Environment variables only. No secrets are needed and no `.env` file is loaded; see `.env.example`.

| Variable | Default | Meaning |
|---|---|---|
| `MISSIONSTATE_INTERPRETER` | `rules` | `rules`, `ollama`, or `auto` (labelled rule fallback) |
| `MISSIONSTATE_DB` | `var/sessions.sqlite3` | session database (git-ignored) |
| `MISSIONSTATE_API` | `http://127.0.0.1:8000` | API address used by the UI |
| `MISSIONSTATE_API_PORT` / `MISSIONSTATE_UI_PORT` | 8000 / 8501 | ports for `run_app.sh` |
| `MISSIONSTATE_OLLAMA_MODEL` | `qwen3:4b` | model tag |
| `OLLAMA_HOST` | `http://localhost:11434` | Ollama server |
| `MISSIONSTATE_UI_TIMEOUT_S` | `240` | UI request timeout |
| `MISSIONSTATE_ROOT` | module directory | override for data paths |

## 5. Ollama and model (optional)
```bash
ollama serve
```
```bash
ollama pull qwen3:4b
```
Model weights are not in this repository. Evaluated digest prefix: `359d7dd4bcda`. Qwen3-4B is
**experimental** in the application (14 of 21 acceptance checks in the last recorded run; rule mode
passed 21 of 21). Those runs were not repeated at project close.

## 6. Launch
```bash
scripts/run_app.sh
```
```bash
MISSIONSTATE_INTERPRETER=auto scripts/run_app.sh
```
UI: http://localhost:8501 · API docs: http://127.0.0.1:8000/docs · stop with Ctrl-C. No authentication
or multi-process locking: do not expose it to a network. Voice input needs the `speech` extra; the first
use downloads a Whisper model. Only a synthesized-audio test was run; **the microphone path is untested**.

## 7. Tests
```bash
.venv/bin/python -m pytest -q
```
```bash
.venv/bin/ruff check .
```
```bash
.venv/bin/mypy src
```
Last recorded result: **503 passed, 9 expected failures** (see section 11). `mypy` does not cover
`analysis/` or `scripts/`.

## 8. Dataset and provenance
`data/processed/final_v1/` is **frozen and synthetic**: generator 0.7, seed 20260922, 1,260 dialogues,
7,856 turns, train/dev/test 756/252/252 dialogues (test: 1,569 turns). `manifest.json`, `dialogues.jsonl`,
`splits/*.jsonl`. Never write into this directory.
```bash
.venv/bin/python scripts/validate_dataset.py --data data/processed/final_v1
```
Expected: 0 hard-check issues; gold replay and resolver agreement 7,856/7,856. A regeneration into a
scratch folder (`scripts/generate_dataset.py --seed 20260922 --dialogues 1260 --schedule weighted --out
<new-dir>`) was byte-identical for `dialogues.jsonl` and all three splits. These are **internal
consistency** results. There is no human annotation, agreement score or human-authored challenge set.

## 9. Reproducing experiments
Saved predictions: `experiments/runs_fullsplit/` (both model systems, full test split) and
`experiments/runs_final/` (rule systems, and the 283-turn model runs). Without a model you can check:
```bash
.venv/bin/python scripts/verify_metrics.py --runs experiments/runs_fullsplit --out /tmp/metric_check.md
```
```bash
.venv/bin/python analysis/safety_replay.py --out analysis/out
```
```bash
.venv/bin/python analysis/policy_sensitivity.py --systems llm llm_nocontext rules rules_nocontext rules_novalidation --out analysis/out
```
Then `analysis/paired_safety.py --out analysis/out`, `analysis/case_audit.py`,
`analysis/unsafe_root_cause_check.py`, `analysis/negation_exposure.py`. New model runs use
`scripts/run_eval.py --system llm|llm_nocontext --split test --prompt v2 --out <new-dir>` at the recorded
commit; each full run took about 11–12 hours with two running at once. Temperature-0 output is not
guaranteed identical across hardware. Details: `docs/REPRODUCING.md` and
`../submission/reproducibility_statement.md`.

## 10. Evaluation method and known limitations
Per turn, with the mission state reset to gold after every turn (optimistic compared with free running).
Full split, per system, as run:

| | state match | operation accuracy | reference resolution | unsafe commits |
|---|---|---|---|---|
| P-LLM (context) | 810/1569 (0.516) | 0.887 | 227/562 (0.404) | 20/300 |
| B2 (no context) | 792/1569 (0.505) | 0.890 | 142/564 (0.252) | 2/300 |

**B1** (whole-state output; 283-turn subset, 48 dialogues) is complete: state match 46/283, all on turns
where the gold state does not change (0/223 on changing turns), below the 60/283 obtained by copying the
input; 54/283 outputs violate the state contract. It is not a controlled comparison
(`docs/B1_EVALUATION_REPORT.md`).

The state-match difference is not significant (p = 0.16). The pre-declared pronoun-coreference endpoint
improves by +0.090 [0.038, 0.141] (n = 312, Holm p = 0.003); it is not externally preregistered.

- **Validator-policy defect:** the runner uses the default `top_only` validator, ignoring each dialogue's
  recorded policy (12 of 252 test dialogues are `strict`). Post hoc, applying recorded policies changes 9
  P-LLM turns and no B2 turns: unsafe commits become 11/300 vs 2/300. As-run figures are the record.
- **Negation defect:** four saved commits turned a prohibition into a task (1 P-LLM, 3 B2). The three B2
  cases are not "unsafe commits" under the benchmark definition, so **B2's lower count does not show it
  is safe.** See `docs/NEGATION_ANALYSIS.md`.
- The resolver accepts any string as a UAV name and can drop a time window.
- High refusal and wrong-commit rates; clarification detection F1 0.007; one model, seed and prompt.

Full list: `docs/KNOWN_LIMITATIONS.md`. Status: `docs/FINAL_HANDOVER.md`.

## 11. Expected-failure tests
`tests/regression/test_negation_polarity.py` has **9 strict expected failures** that document the open
negation defect, and 1 passing test of the guarded path. They are **not** passing functional tests. With
`--runxfail` they fail. If a change fixes the defect they become unexpected passes and fail the suite
until the markers are removed; a fix also needs re-evaluation on new data before any result is claimed.

## 12. Citation and licence
**No licence has been granted.** `pyproject.toml` says `Proprietary-Research`, and there is no `LICENSE`
file. Authors, affiliations and a citation entry are **not yet confirmed**; do not infer them from the
git history.
