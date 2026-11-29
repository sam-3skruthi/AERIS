# Technical Requirements Document (TRD)

## 1. Recommended stack

### Backend
- Python 3.11+
- FastAPI
- Pydantic v2
- Uvicorn
- SQLModel or SQLite-backed repository for persistence

### NLP/ML
- PyTorch
- Hugging Face Transformers
- scikit-learn
- pandas / numpy
- evaluate or custom metric utilities

### LLM runtime
Preferred MVP:
- Ollama local runtime
- Qwen3-4B-Instruct-2507 as primary candidate
- JSON-schema structured output via Pydantic

Alternative runtime:
- Hugging Face Transformers / vLLM if GPU serving is required.

### Frontend
- Streamlit for the first demo.
- Optional later replacement with React.

### Dev/test
- pytest
- ruff
- mypy where practical
- pre-commit optional

## 2. High-level architecture

```text
User
  |
  v
Conversation API / UI
  |
  v
Turn Normalizer
  |
  v
Semantic Parser (LLM, structured JSON)
  |
  +----> Turn representation
  |
  v
Context Resolver
  |
  v
Update Interpreter
  |
  v
Deterministic Mission State Engine
  |
  v
Conflict / Constraint Validator
  |
  +---- valid ----------> Commit State Version
  |
  +---- invalid --------> Clarification / Conflict Response
  |
  v
Mission State + Diff + Audit Log
```

## 3. Separation of concerns

### LLM responsibilities
- Understand natural language.
- Extract semantic fields.
- Identify likely operation.
- Resolve uncertain linguistic references when evidence exists.
- Generate clarification wording.

### Deterministic responsibilities
- State mutation.
- Versioning.
- Diff calculation.
- Schema enforcement.
- Hard constraint checks.
- Conflict checks defined by machine-readable rules.
- Commit/rollback.

### Evaluation responsibilities
- Compare predicted turn structures to gold labels.
- Compare final states to gold states.
- Record errors by conflict type.

## 4. Canonical schema

A simplified state model:

```json
{
  "mission_id": "M-001",
  "version": 3,
  "objective": "survey priority zones",
  "tasks": [
    {
      "task_id": "T1",
      "action": "survey",
      "target": "Zone A",
      "priority": 2,
      "status": "active",
      "fallback": true
    }
  ],
  "constraints": [],
  "time_windows": [],
  "dependencies": [],
  "resources": [],
  "references": {},
  "metadata": {
    "source_turn": 3
  }
}
```

The exact schema must be encoded as Pydantic models and JSON Schema. Avoid free-form dictionaries except for explicitly versioned extension fields.

## 5. Turn semantic schema

```json
{
  "intent": "modify_mission",
  "operation": "MODIFY",
  "target_type": "task",
  "target_id": "T1",
  "action": "survey",
  "entities": [],
  "spatial": [],
  "temporal": [],
  "priority": null,
  "constraints": [],
  "references": [],
  "dependencies": [],
  "confidence": 0.0,
  "needs_clarification": false,
  "clarification_reason": null
}
```

## 6. Update semantics

### ADD
Create a new task/constraint/route/priority rule.

### MODIFY
Change selected fields while preserving unspecified fields.

### REMOVE
Deactivate/remove an explicitly identified object.

### OVERRIDE
Replace an earlier instruction when the language explicitly changes precedence.

### CLARIFY
Do not modify state. Ask for missing or ambiguous information.

### NO_OP
No mission-state change is required.

## 7. Conflict rules

Implement rules as pure functions.

Examples:
- Same task cannot simultaneously be “cancelled” and “active”.
- A task cannot depend on a task that does not exist.
- Mutually exclusive time windows must be detected.
- “Highest priority” must not create duplicate highest-priority ranks without an explicit tie policy.
- Spatial target references must resolve to exactly one known entity or trigger clarification.
- An update that says “cancel the previous route” must have a resolvable antecedent.

Do not use an LLM to decide whether a hard deterministic conflict exists after state materialization.

## 8. API

### POST /sessions
Create a session.

### GET /sessions/{session_id}
Return current session metadata and state.

### POST /sessions/{session_id}/turns
Body:
```json
{
  "text": "Prioritize Zone C, but keep Zone A as backup."
}
```
Response:
```json
{
  "status": "accepted",
  "turn": {},
  "state": {},
  "diff": {},
  "conflicts": [],
  "clarification": null
}
```

### POST /sessions/{session_id}/reset
Reset to initial state.

### GET /sessions/{session_id}/history
Return state/version history.

### POST /evaluate
Run an evaluation configuration over a benchmark split.

## 9. Persistence

SQLite for MVP.

Tables:
- sessions
- turns
- states
- state_diffs
- evaluation_runs

Every committed state is immutable. Never overwrite historical state rows.

## 10. LLM prompt contract

The LLM receives:
- schema definition
- current mission state
- recent conversation turns
- current user turn
- strict instruction not to invent entities or constraints

The LLM returns only the turn schema.

Example system rule:
> Treat current mission state as authoritative. Never invent a target, location, task ID, time, or constraint. If a reference cannot be uniquely resolved, set needs_clarification=true.

## 11. Reliability strategy

1. Request structured output.
2. Parse with Pydantic.
3. Validate semantic enum values.
4. Run deterministic state transition.
5. Run deterministic conflict validator.
6. Commit only on success.
7. Store all intermediate artifacts for evaluation.

## 12. Logging

Store:
- session id
- turn id
- raw text
- parsed structure
- parser latency
- validation result
- state version before/after
- diff
- error type

Do not store API secrets.

## 13. Testing layers

### Unit
State operations, conflict rules, reference resolution utilities, schema validation.

### Integration
LLM parser → resolver → state engine → validator.

### Regression
A fixed golden set of mission dialogues.

### Benchmark
Full train/validation/test evaluation.

## 14. Security/safety boundaries

This is a research prototype. It must not send real flight commands. The API must expose structured mission specifications only.
