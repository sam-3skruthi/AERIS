# AERIS frontend — implementation

> **Superseded 2026-11-27.** The UI now has five sections (Mission Control, Mission State, Decision
> Trace, Mission History, Research Lab) with a deep-navy theme. Pages are `pages/mission_control.py`,
> `mission_state.py`, `decision_trace.py`, `history.py`, `research.py`; plain-language outcome text is
> built in `view_models.py`. The API contract is unchanged except that a session that fails to replay now
> returns HTTP 409. The text below describes the earlier six-page UI.


Retained architecture: **Streamlit UI → FastAPI → `MissionOrchestrator` → (interpreter, resolver, validator, engine) → SQLite**.
The UI contains no mission logic, no second backend and no second state engine; it reads and writes only through HTTP.

## Files (`src/missionstate/ui/`)
| File | Role |
|---|---|
| `streamlit_app.py` | entry point (3 lines) |
| `aeris/app.py` | shell: header, nav, health chips, session resume/switch/create, page dispatch |
| `aeris/client.py` | HTTP client with explicit connect/read timeouts; failures become `ApiError(kind, detail)` |
| `aeris/theme.py`, `aeris/components.py` | tokens/CSS and escaped HTML helpers |
| `aeris/view_models.py` | pure functions: names, table rows, pipeline stages, diff lines, history rows |
| `aeris/research_data.py` | read-only loaders for experiment folders and dataset facts (classification by provenance) |
| `aeris/speech_cache.py` | cached local Whisper transcriber |
| `aeris/pages/command.py` … `research.py` | the six destinations |

## Destination → data source
| Destination | Data (all real) |
|---|---|
| Command Workspace | `GET /sessions/{id}/state`, `/history`, `/context`; `POST /sessions/{id}/instructions` |
| Mission Overview | same GETs; counts computed from the state and history |
| Mission State | `GET …/state` and `…/state?version=n`; tables from the state JSON; JSON download |
| Validation Center | `/history`: five stages derived from each persisted `TurnRecord` (`view_models.pipeline_stages`) |
| Mission History | `/history` (SQLite-backed); detail view = same renderer as the inspector |
| Research & Evaluation | files under `experiments/` and `data/processed/final_v1/` (never recomputed) |

Only one API addition was needed: `GET /sessions/{id}/context` (pending clarification, resolver mode, counts), tested in `test_api.py`.

## Command Workspace
Three columns: **Mission context** (version, tasks, UAV resources, zones, constraints, object inspector) · **Operator conversation** (timeline from persisted history, text composer, examples that go through the real pipeline, voice expander, clarification banner) · **Interpretation inspector** (turn selector; interpretation → resolution → validation → transition → state diff). The inspector states plainly that the API exposes resolved ids per turn but not a per-expression binding table.

## Behaviour guarantees
- **No frontend-only mutation:** every change is a `POST …/instructions`; the page is rebuilt from backend responses.
- **No duplicate submission:** composer is a Streamlit form (event fires once per click); an in-flight guard (`busy`) blocks re-entry; test `test_no_duplicate_submission_on_reruns`.
- **No silent session replacement:** the active session id is shown and kept in `?session=`; switching or creating a session requires an explicit button and the previous session stays stored; test `test_session_switch_does_not_silently_replace`.
- **Failures are shown, not hidden:** backend down → error panel (Research page still works offline); API/timeout errors → red message; a rejected conflict, clarification or unsupported verdict is rendered with its real status and the unchanged state version.
- **Loading state:** a spinner names the pipeline stages during submission; read timeout default 240 s (`MISSIONSTATE_UI_TIMEOUT_S`).
- **Escaping:** all dynamic text is HTML-escaped.
- **Persistence:** history and state shown after an API restart are loaded from SQLite; test `test_session_resumes_after_api_restart`.

## Voice
`st.audio_input` → `Transcriber` (faster-whisper `tiny.en`, local CPU) → editable text area → **Submit transcription** → `POST …/instructions` with `input_source="voice"` and the raw transcript preserved. Voice never calls anything else. If speech is not installed or fails, the error is shown and typed input keeps working.

## Known limitations of the frontend
No per-expression reference-binding display (API does not expose it); the history table is not paginated; the Research page lists runs from the local checkout only; no mobile-specific layout work beyond Streamlit's column stacking; microphone capture is unverified (see acceptance document).
