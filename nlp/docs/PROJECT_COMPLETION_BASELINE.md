# Project completion baseline (AERIS completion mission)

## 1. Repository and entry points
| Item | Value |
|---|---|
| Repository root | `/Users/aeris-user/Developer/drone` (git initialised at the start of this mission; there was **no** version control before) |
| Main module | `nlp/` (package `missionstate`, src layout) |
| Application start | `nlp/scripts/run_app.sh` → API `uvicorn missionstate.api.app:create_app --factory` (port 8000) + Streamlit `src/missionstate/ui/streamlit_app.py` (port 8501) |
| API entry | `missionstate.api.app:create_app` (factory; there is no module-level app) |
| Frontend entry | `src/missionstate/ui/streamlit_app.py` → `missionstate.ui.aeris.app.main()` |
| Tests | `pytest` from `nlp/` (`testpaths=["tests"]`) |
| Acceptance | `scripts/acceptance_test.py` |
| Evaluation | `scripts/run_eval.py`, `make_report.py`, `analyze_runs.py`, `inventory_experiments.py` |
| Dataset generation | `scripts/generate_dataset.py` — **not run in this mission; do not run against `final_v1`** |

## 2. Git baseline
- **Baseline commit `6005761`** ("Baseline: state of the repository at the start of the AERIS completion mission") records the tree exactly as it stood before any edit of this mission. Author identity is a placeholder (`aeris-user <noreply@local>`); nothing was pushed and no remote exists.
- `.gitignore` (repo root) was written **before** staging. Ignored: `.venv`, caches, `nlp/var/` (runtime sessions), `*.sqlite3`, `.env*` (except `.env.example`), keys, `nlp/paper/build/`, and `nlp/data/processed/*` **except** `final_v1`. The two rejected candidates (`final_v1_candidate`, `final_v1_candidate_gen06`) and the processed pilots remain on disk, untouched, untracked; their provenance is described in `docs/FINAL_DATASET_PROTOCOL.md`.
- Staged-file review: 296 files, largest = `final_v1` dialogue/split files (25/15/5 MB). Secret scan (api key / token / password patterns): only `.env.example` matched on a keyword and contains no secret.
- Later commits: `909082b` (backend hardening + provenance, code freeze), `013ea82` (run_eval provenance fix), `f5b192a` (AERIS frontend), `c0371f8` (resource-leak fix, tooling). Full list: `docs/EXPERIMENT_PROVENANCE_INVENTORY.md`.

## 3. Preservation record
| Artifact | Action | Evidence |
|---|---|---|
| `data/processed/final_v1/` | untouched | file sha256 list in `EXPERIMENT_PROVENANCE_INVENTORY.md`; manifest md5 `e0bf58a4913ceeeb327677c47770d857` identical to the value recorded before the mission |
| `data/frozen/*` pilots | untouched | tree hashes in the inventory |
| `experiments/runs`, `runs_postfix`, `superseded`, `logs` | untouched; new runs only in `runs_final*` | per-run config/predictions hashes in the inventory |
| the user's running application (started 23:17 by `run_app.sh`) and `nlp/var/sessions.sqlite3` | not stopped, not read except a read-only listing of session ids | I used separate ports (8100/8600/8765…) and temporary databases |

## 4. Dependencies
- `uv.lock` was stale (`uv lock --check` failed). Regenerated with `uv lock`; `uv lock --check` now passes (111 packages). Optional extras `api`, `ui`, `llm`, `speech` are in the lock.
- Fresh-environment install test: see `docs/FINAL_PROJECT_COMPLETION_REPORT.md` (separate venv, full test run).
- Versions in the working environment (2026-11-23): Python 3.12.15, pydantic 2.14.4, fastapi 0.165.0, starlette 1.10.0, uvicorn 0.54.0, streamlit 1.67.0, httpx 0.28.1, faster-whisper 1.2.1, ctranslate2 4.9.1, av 16.1.0 (pinned `<17`), pytest 9.2.0, ruff 0.17.6, mypy 2.4.1; Ollama 0.40.14 with `qwen3:4b` (digest 359d7dd4bcda…).

## 5. Configuration (actual loading behaviour)
Environment variables read **by the code**: `MISSIONSTATE_INTERPRETER` (rules|ollama|auto), `MISSIONSTATE_DB`, `OLLAMA_HOST`, `MISSIONSTATE_OLLAMA_MODEL`, `MISSIONSTATE_API`, `MISSIONSTATE_UI_TIMEOUT_S`, `MISSIONSTATE_ROOT`. **No code loads a `.env` file** (earlier `.env.example` text implied it did; corrected). Streamlit itself loads `nlp/.streamlit/config.toml` when started from `nlp/`. No credentials are required anywhere.

## 6. UI ownership investigation
Nine files appeared during the previous sprint between 21:43 and 21:45 that were not written by the assistant session: `ui/theme.py`, `ui/backend.py`, `ui/evaldata.py`, `ui/components.py`, `ui/views/{mission_control,nlp,explorer,validation}.py` (+ `.streamlit/config.toml`, navy theme).
- **Which UI the startup script uses:** only `ui/streamlit_app.py`. None of the nine files is imported by it, by `run_app.sh`, by tests, or by the API. (`views/*` import `ui.backend/components/theme`; `backend.py` creates its *own* in-process `MissionOrchestrator` without the SQLite store.)
- **Author:** unknown. All files are owned by the local user; `list_sessions` shows no other session for this repository; `plotly` (used by them) is not a declared dependency.
- **Decision (recorded, reversible):** files were **not deleted, moved or edited**. They are committed in the baseline (`6005761`) and kept in place. They are excluded from the ruff and mypy gates by explicit, commented entries in `pyproject.toml` (this removes 15 lint/type errors from the gate without hiding any error in the AERIS/backend code). `.streamlit/config.toml` was replaced by the AERIS pure-black theme; the previous file is recoverable from `6005761`. If the owner wants them: add `plotly` to a `ui-legacy` extra, fix the typing errors, route them through the API, add tests. If not: `git rm` them.

## 7. Documentation corrections made
Persistence is SQLite-backed (older text said "in-memory only"); voice is a verified transcribe→edit→submit path with a **synthesized-audio** test only; interpreter selection is `rules|ollama|auto` (default `rules`); startup uses the factory entry; `.env` is not loaded. Files updated: `README.md`, `PROJECT_STATUS.md`, `docs/APPLICATION.md`, `docs/REPRODUCING.md`, `docs/TROUBLESHOOTING.md`, `.env.example`.
