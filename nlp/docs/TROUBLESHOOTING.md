# Troubleshooting

| Symptom | Cause / fix |
|---|---|
| UI says "API not reachable" | Start via `scripts/run_app.sh`, or `uvicorn missionstate.api.app:create_app --factory --port 8000`; check `MISSIONSTATE_API`. |
| Every turn is "Not understood" with `MISSIONSTATE_INTERPRETER=ollama` | Ollama not running or model missing: `ollama serve`, `ollama pull qwen3:4b`; or use `auto` (labelled rule fallback) / `rules`. |
| Ollama HTTP 501 "structured output is unavailable" | Some local models (e.g. `qwen3.5:9b` on this machine's Ollama build) reject JSON-schema `format`; use `qwen3:4b` or `qwen3:14b`. |
| Qwen asks "Which place does the restriction apply to?" | The 4B model omitted the target; answer by restating the full instruction. Use rule mode for deterministic phrasing. |
| LLM is slow (5–15 s per turn) | Expected for a local 4B model; two simultaneous users share one GPU. |
| Voice: `faster-whisper is not installed` | `uv pip install -e ".[speech]"`. First transcription downloads the `tiny.en` model (~75 MB, needs internet). |
| Voice: `open() got an unexpected keyword argument 'metadata_errors'` | PyAV 19.x is incompatible with faster-whisper 1.2.1; the `speech` extra pins `av>=14,<17`. |
| `CorruptSessionError` on a session | Stored history no longer reproduces the stored states (database edited, or resolver code changed since the session was written). Other sessions are unaffected. |
| Sessions "disappeared" | The DB path is relative to the API's working directory (`var/sessions.sqlite3`); set `MISSIONSTATE_DB` to an absolute path. |
| Port in use | Change `--port` in `scripts/run_app.sh` and `MISSIONSTATE_API`. |
| `mypy src` / `ruff check .` report errors in `ui/components.py`, `ui/views/*` | Files not written by this sprint's session; see PROJECT_STATUS.md. All other code is clean. |

## Added in the AERIS mission
| Symptom | Cause / fix |
|---|---|
| UI shows "Backend unavailable" | API not running or `MISSIONSTATE_API` wrong. `scripts/run_app.sh`; Research & Evaluation still works offline. |
| Clicking Send does nothing visible | Press Enter or click Send once; a spinner shows while the pipeline runs (LLM mode can take 5–15 s). Do not double-click: an in-flight guard ignores re-entry. |
| "Which task do you mean by 'that'…" although I only have one idea in mind | Application mode asks when the previous turn did not touch the referenced kind of object (e.g. after "Do not enter Zone Red." say "Cancel the survey." or "Cancel T-1."). Strict mode is stored per session. |
| Instruction answered "Not supported: …" | Concept outside the ontology (e.g. ground robots). Nothing was changed. |
| LLM mode answers "I could not tell what change you want" | The model returned NO_OP for a non-acknowledgement; the system refuses to report that as success. Rephrase, or use rule mode. |
| Session list empty after moving the project | Sessions live in `var/sessions.sqlite3` relative to `nlp/`; copy it or set `MISSIONSTATE_DB`. |
| `.env` values ignored | No code loads `.env`; export variables in the shell that starts `run_app.sh` (see `.env.example`). |
| Screenshots script fails | `scripts/capture_screenshots.py` needs Google Chrome at `/Applications/Google Chrome.app` and `websockets`; it is optional tooling. |
| `mypy`/`ruff` mention `ui/components.py` etc. | Those nine files are excluded on purpose (see `docs/PROJECT_COMPLETION_BASELINE.md` §6). |
