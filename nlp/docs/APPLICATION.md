# Application: architecture, setup, API (as actually implemented)

## Pipeline (production code: `src/missionstate/orchestration/service.py`)

```
operator text (typed, or Whisper transcript confirmed/edited by the operator)
 -> SemanticInterpreter   rules | StructuredOutputInterpreter(OllamaProvider)   [only model inference]
 -> ContextResolver       references, aliases, canonical vocabulary, clarification  [deterministic]
 -> UpdateRequest
 -> RuleValidator         17 rules, 8 conflict classes                                 [deterministic]
 -> state.apply           COMMITTED (v+1) | NO_CHANGE | NOT_APPLIED                    [deterministic]
 -> TurnRecord            history, provenance, diff, operator message
```

* `MissionOrchestrator` holds per-session `SessionContext` + history + one state snapshot per version.
  A session is updated only after the whole pipeline succeeded; parser/provider failure or an
  internal error leaves state and context untouched (and is recorded in the history).
* Voice is only an input *label* (`input_source="voice"`, `raw_transcript` kept next to the edited text).
  There is no path from audio to state.
* Sessions, every turn and every committed state version are persisted in SQLite (`orchestration/store.py`); a restarted API rebuilds a session by deterministic replay (see the persistence section below).

## Setup

```bash
cd nlp
uv venv && uv pip install -e ".[dev,api,ui,llm]"      # speech: add ".[speech]"
ollama serve &                                        # real LLM runtime
ollama pull qwen3:4b                                  # default model (MISSIONSTATE_OLLAMA_MODEL to change)
```

## Run

```bash
MISSIONSTATE_INTERPRETER=rules  scripts/run_app.sh     # deterministic rule parser
MISSIONSTATE_INTERPRETER=ollama scripts/run_app.sh     # real LLM interpreter (Ollama)
```
API: http://127.0.0.1:8000 (`/docs` for OpenAPI) · UI: http://localhost:8501

## API
| Method | Path | Purpose |
|---|---|---|
| POST | `/sessions` | new session -> `{session_id, interpreter}` |
| POST | `/sessions/{id}/instructions` | `{text, input_source: text|voice, raw_transcript?}` -> `TurnRecord` (interpretation, request, validation, conflicts, transition, diff, message) |
| GET | `/sessions/{id}/state[?version=n]` | current or historical `mission-state/v1` |
| GET | `/sessions/{id}/history` | all turns incl. failed ones |
| GET | `/sessions/{id}/diffs` | diffs of committed turns |
| GET | `/health` | interpreter name |

## Scenarios
`scripts/demo_scenarios.py [--interpreter rules|ollama] [--md file]` runs the 8 mandatory
scenarios through the orchestrator; output for the rule interpreter: `docs/DEMO_SCENARIOS_RULES.md`.

## Ambiguity policy (unchanged, DEC-024/046)
A bare "that/it" resolves to the most salient object of the most recent turn that touched a
candidate; it asks for clarification only if that salient group still has several candidates.
So "Cancel that." after two tasks created in *different* turns removes the newer one. This is the
dataset-gold policy; a stricter policy would change gold and is a research decision, not a patch.

## Update (persistence, fallback, factory)
* **Persistence:** `orchestration/store.py` (SQLite, stdlib). Each turn and each committed state version is stored
  atomically. On restart a session is rebuilt by **deterministically replaying the stored interpretations**
  (the LLM is not called) and cross-checked against stored states (`CorruptSessionError` on mismatch).
  Test: `tests/integration/test_persistence.py`, acceptance check 11. Limits: single process/file; a storage
  failure after an in-memory commit is not rolled back.
* **Start:** `uvicorn missionstate.api.app:create_app --factory` (no module-level app); `GET /sessions` lists sessions.
* **Interpreter modes:** `rules`, `ollama` (strict; failures are contained as NOT_UNDERSTOOD), `auto`
  (Ollama if reachable with the model installed, otherwise the rule interpreter named
  `rules[fallback: Ollama/model unavailable]`).
* The Ambiguity policy above is unchanged.

## Update 2 (AERIS completion mission)
* **Frontend:** the Streamlit UI is now AERIS (`ui/aeris/`, six destinations); see `docs/AERIS_FRONTEND_IMPLEMENTATION.md`. It talks only to the API.
* **API addition:** `GET /sessions/{id}/context` → `{interpreter, strict_salience, state_version, turns, pending_question}`.
* **Strict references (application default):** a pronoun is resolved by salience only if the *most recent* salient turn touched a candidate of that kind; otherwise the operator is asked. A turn that states its own action is never consumed as the answer to a pending clarification. The mode is stored per session (so replay after restart is exact). The evaluation harness and dataset gold keep the lenient policy.
* **OVERRIDE** needs explicit supersession language in the interpreted item (an override verb or precedence phrase); an interpreter merely labelling a turn OVERRIDE is not enough.
* **NO_OP guard:** an interpreter's NO_OP for text that is not a genuine acknowledgement becomes a clarification ("I could not tell what change you want"), never a silent success.
* **Provider failures** (timeout/refused) are not retried inside one turn and surface as "Not understood"; attempts and the last raw model output are recorded for evaluation runs.
* **Persistence:** SQLite with a migration for the per-session resolver-mode column.
