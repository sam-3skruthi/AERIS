# End-to-end acceptance report (2026-11-23)

Script: `scripts/acceptance_test.py` — starts the real API process (temporary SQLite file), drives all
workflows over HTTP, **restarts the API process**, checks persistence, then drives the Streamlit UI headlessly
(`streamlit.testing.AppTest`) against the live API. Raw logs: `experiments/logs/acceptance_*_final.log`.

## Rule-interpreter mode: 21 / 21 PASS
API start · valid instruction committed · follow-up reference modifies existing task · conflict rejected with
state unchanged · ambiguity → clarification with state unchanged, answer completes it · unique task removed ·
explicit override then previously blocked task allowed · unsupported request is not a no-op and leaves state
unchanged · UAV assignment not dropped and no bogus entity · versioning/history monotone, historical version
retrievable · Whisper transcription of a synthesized utterance · edited transcript submitted through the same
pipeline with `input_source=voice` and raw transcript preserved · **state and history identical after API
restart**, context survives restart · UI loads, UI instruction reaches backend state, UI shows conflict rejection.

## Qwen3-4B (Ollama) mode: 14 / 21 PASS — NOT a full pass
PASS: API start, valid add, follow-up reference, remove, unsupported, versioning/history, historical versions,
Whisper, voice-through-pipeline, persistence (state, history, context), UI load and UI→backend.
FAIL (7): conflict rejection, ambiguity (and its answer), explicit override (and the follow-up), UAV-resource
check, UI conflict display. Cause (diagnosed manually): the 4B model omits the *target* of "Do not enter Zone Red."
and the `declared` flag of new places; the deterministic layer then asks for clarification (no state change)
instead of recording the restriction, so later steps find no constraint. No state corruption or unsafe commit was
observed in this run, but the LLM mode does **not** meet the demonstration gate. Rule mode is the verified path.

## Fresh-environment install test
`uv venv` (new directory) + `uv pip install -e ".[dev,api,ui,llm,speech]"` + `pytest`: 426 passed, on the same machine with warm package caches. Not tested on any other machine/OS.

## Other verification
`pytest`: 426 passed. `ruff check .`: 1 error (in `ui/components.py`, not written by this sprint's session).
`mypy src` (strict): 14 errors in 5 files, all in the separately created UI files (below); 0 in other files.
Dataset validator: 0 hard issues, resolver agreement 7856/7856. Manuscript compiles.

## Files responsible for the remaining lint/type errors (not modified)
`src/missionstate/ui/components.py` (RUF028; untyped `plotly` import), `ui/views/validation.py`, `ui/views/mission_control.py`,
`ui/views/nlp.py` (missing annotation, Optional state misuse), `ui/views/explorer.py` (bare `dict`). Also present
and untested by me: `ui/backend.py`, `ui/theme.py`, `ui/evaldata.py`, `.streamlit/config.toml`. They import
`missionstate.api.app.build_interpreter` and `MissionOrchestrator` in-process (no persistence) and appeared at
21:43–21:45 while this session was working; their author is unknown to me. They are neither used by `scripts/run_app.sh` nor verified.
