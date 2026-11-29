> **Superseded (2026-11-26).** This is an earlier checklist, kept as history. See `docs/FINAL_HANDOVER.md`.

# Final handover checklist

Legend: ✅ verified in this session · 🟡 partial / stated gap · ❌ not done · 👤 needs a person.
Supersedes the earlier `../FINAL_HANDOVER_CHECKLIST.md` (kept for history).

## 1. Get it running (a new researcher, from nothing)
```bash
cd nlp
uv venv && uv pip install -e ".[dev,api,ui,llm,speech]"
ollama serve & ollama pull qwen3:4b        # optional: LLM mode
scripts/run_app.sh                          # UI :8501, API :8000/docs
```
| Check | Status | Note |
|---|---|---|
| `uv lock --check` passes | ✅ | lockfile regenerated this mission |
| Fresh-environment install | ❌ 👤 | two attempts failed on network/DNS mid-download, not on the lockfile — retry on a stable connection |
| `scripts/run_app.sh` starts both services | ✅ | re-tested on alternate ports; ports configurable via `MISSIONSTATE_API_PORT` / `MISSIONSTATE_UI_PORT` |
| Stop procedure | ✅ | Ctrl-C stops both (trap kills the API child) |
| Config without secrets | ✅ | `.env.example`; **no code loads `.env`** — export the variables |
| Second machine / OS / Python 3.11 | ❌ 👤 | only macOS arm64 + Python 3.12.15 tested |

## 2. Quality gates (last run this session)
| Gate | Result |
|---|---|
| `pytest -q` | ✅ **490 passed** |
| `ruff check .` | ✅ All checks passed |
| `ruff format --check .` | 🟡 1 file (`src/missionstate/parsing/rules.py`) — **verified unformatted at baseline too**; left alone deliberately |
| `mypy src` (strict) | ✅ no issues in 81 files |
| Dataset validation | ✅ 0 hard issues; resolver agreement 7856/7856 |
| Acceptance (rules) | ✅ 20/20 |
| Acceptance (qwen3:4b) | 🟡 14/21 — experimental |
| Manuscript compiles | ✅ 0 errors |

## 3. The 15 critical scenarios
✅ All 15 pass through the production orchestrator in application mode
(`tests/acceptance/test_aeris_critical_scenarios.py`): add, UAV assignment, modify, remove, override,
ambiguity→clarification, conflict rejection, unsupported, no-change, multi-turn reference, temporal
dependency, multiple candidates, malformed/hallucinated LLM output, provider unavailable, restart.

## 4. Data and experiments
| Item | Status |
|---|---|
| `data/processed/final_v1` untouched | ✅ hashes in `docs/EXPERIMENT_PROVENANCE_INVENTORY.md` |
| Historical runs preserved | ✅ `experiments/runs/`, `runs_postfix/`, `superseded/` |
| Final runs with provenance | ✅ `experiments/runs_final/` (git `013ea82`, clean, prompt v2) |
| Full-split model runs | 🟡 **in progress**, streaming to `experiments/runs_fullsplit/`; not reported |
| B1 whole-state baseline | 🟡 implemented, **NOT RUN** (GPU budget) |
| Independent human set | ❌ 👤 infrastructure complete, **no data** |
| Reproduction commands | ✅ `docs/REPRODUCING.md` |

## 5. Things only a person can do now
1. 👤 **Confirm author identifiers** (two conflicting values for one co-author; withheld), names, affiliations, emails.
2. 👤 **Put the circulated paper PDF in `docs/reference/`** so it can be diffed against the revision.
3. 👤 **Recruit 3–5 contributors + 2 annotators + 1 adjudicator** for AERIS-Independent-150.
4. 👤 **Run the manual microphone test** (`docs/AERIS_FRONTEND_ACCEPTANCE.md`, ~5 min).
5. 👤 **Clean install on a second machine.**
6. 👤 **Decide the fate of the nine unreviewed UI files** (`ui/components.py`, `ui/backend.py`, `ui/theme.py`, `ui/evaldata.py`, `ui/views/*`): adopt and fix, or `git rm`. They are unused and excluded from the gates.
7. 👤 **Decide whether to publish a repository**, then add its URL and commit to the paper.

## 6. Machine work that is queued and specified
- Finish the full-split model runs (in progress) and regenerate reports with `--runs experiments/runs_fullsplit`.
- Run B1 with a longer per-request timeout on an unloaded GPU.
- Confirm the two diagnosed defects on the **dev** split (declaration verbs `register`/`define` have no canonical mapping; destination encoded as a relation), fix, re-run test. Do not fix from test-split evidence.
- Add a second model (`qwen3:14b` is installed; `qwen3.5:9b` rejects JSON-schema decoding on this Ollama build).

## 7. Where everything is
`README.md` · `PROJECT_STATUS.md` · `docs/APPLICATION.md` · `docs/AERIS_{DESIGN_SYSTEM,FRONTEND_IMPLEMENTATION,FRONTEND_ACCEPTANCE}.md` ·
`docs/REPRODUCING.md` · `docs/EXPERIMENT_PROVENANCE_INVENTORY.md` · `docs/RESEARCH_VALIDATION_STATUS.md` ·
`docs/ERROR_ANALYSIS.md` · `docs/CONTEXT_SUBSET_ANALYSIS_283.md` · `docs/VALIDATOR_RULE_COVERAGE.md` ·
`docs/RELATED_WORK_REVIEW.md` · `docs/INDEPENDENT_DATASET_PROTOCOL.md` · `docs/KNOWN_LIMITATIONS.md` ·
`docs/MANUSCRIPT_CHANGELOG.md` · `docs/RESPONSE_TO_MENTOR.md` · `docs/FINAL_PROJECT_AUDIT.md` ·
`paper/` · `independent/` · `../FINAL_RESEARCH_AUDIT.md`
