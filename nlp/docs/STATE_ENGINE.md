# Deterministic State Engine — semantics (Task 1)

Code: `src/missionstate/state/{engine,diff,ids}.py`; schemas:
`src/missionstate/schema/{turn,update,transition}.py`.

## 1. Pipeline position

```
TurnSemantic (raw)  --context/-->  UpdateRequest (canonical)  --state.apply-->  TransitionResult
                                          ^                          |
                                          |                   Validator (injected; validation/)
```

`apply(state, request, validator=None) -> TransitionResult` is a **pure
function**. It is the only code that constructs `MissionState` values with
`state_version ≥ 1` (DEC-012, enforced by `tests/unit/test_architecture_boundaries.py`).

## 2. Algorithm

1. `request.resolution ≠ VALID` (context/ could not ground the turn) →
   `NOT_APPLIED`, forwarding the request's `conflicts` and `clarification`.
2. `operation = NO_OP` → `NO_CHANGE`.
3. Build a **candidate** state by applying the payload literally. Any
   structural impossibility raises a typed `Conflict` → `INVALID_REQUEST`,
   `NOT_APPLIED`.
4. Call the injected `Validator(before, request, candidate)`. Non-`VALID`
   verdict → `NOT_APPLIED` with its conflicts/clarification.
5. Compute the diff. Empty diff → `NO_CHANGE` (DEC-014, no phantom version).
   Otherwise → `COMMITTED`: `state_version + 1`, `metadata = {source_turn_id,
   previous_state_version}`.

Guarantees (all tested, incl. 25 seeded random sequences × 40 turns):

| Guarantee | Where enforced |
|---|---|
| Non-committed result returns the **same state object**; diff empty | engine + `TransitionResult` validator |
| `COMMITTED` ⇒ `state_version` exactly +1 | `TransitionResult` validator |
| `mission_id` preserved | `TransitionResult` validator |
| Inputs never mutated | frozen models + test |
| Same inputs ⇒ same result | test |
| Candidate always satisfies contract invariants | contract model (safety net) |
| Validator is called only with a structurally valid candidate; never for `NO_OP` or structural failures | test |

## 3. Operation semantics

| Operation | Allowed payload sections | Effect | Structural failures (→ `INVALID_REQUEST`) |
|---|---|---|---|
| **ADD** | ≥1 of `new_entities`, `new_relations`, `new_tasks`, `new_constraints`, `new_resources`, `new_temporal`, `new_dependencies`; `*_changes` and `objective` may ride along (compound updates, DEC-019); no removals/overrides | Creates objects. Ids: explicit or engine-assigned `T-n`/`C-n`/`TW-n`/`D-n` (max numeric suffix + 1). Entities/resources always carry explicit ids. | duplicate id → `<kind>_conflict`; unknown target/subject/task → `reference_conflict`; self-dependency → `dependency_conflict`; duplicate relation → `spatial_conflict` |
| **MODIFY** | `task_changes`, `constraint_changes`, `temporal_changes`, `objective`, plus attachments (`new_entities`, `new_relations`, `new_temporal`, `new_dependencies`); no creations of tasks/constraints/resources, no removals/overrides | Partial field update: only named fields change; `parameters` are **merged**; `clear` sets `target`/`priority` to `None`; `temporal_changes` **replace** the window (A9: no duplicate). Task `status` may only become `completed`. **Never re-ranks priorities** (DEC-013). | unknown id → `reference_conflict`; task not `active` → `task_conflict`; constraint not `active` → `constraint_conflict` |
| **REMOVE** | `remove_ids`, `remove_relations` only | Tasks → `status=cancelled` (persist, id never reused); constraints → `status=cancelled`; windows/dependencies/resources/relations → deleted. | already cancelled/overridden → `task_conflict`/`constraint_conflict`; entity → `spatial_conflict` (entities are never removed); unknown → `reference_conflict` |
| **OVERRIDE** | `override_ids` (≥1) plus any additions/changes; no removals | Targets must be **active constraints** → `status=overridden` (kept for audit); the accompanying payload (the superseding instruction) is applied in the same transition. | target is a task/unknown → `reference_conflict`; constraint not active → `constraint_conflict` |
| **CLARIFY** | none; requires `resolution=NEEDS_CLARIFICATION` + `clarification` | `NOT_APPLIED`; question returned. | — |
| **NO_OP** | none | `NO_CHANGE`; version unchanged. | — |

Order of application inside one request: entities → relations → tasks →
constraints → resources → windows → dependencies → task changes → constraint
changes → window changes → removals → overrides → objective. Order only
affects referential checks (e.g. a new window may reference a task created in
the same request).

## 4. Outcome vocabulary (DEC-010 + DEC-014)

| `validation` | `outcome` | state |
|---|---|---|
| `VALID`, effective change | `COMMITTED` | new version |
| `VALID`, no effective change (`NO_OP` or values already hold) | `NO_CHANGE` | same object |
| `NEEDS_CLARIFICATION` / `UNSUPPORTED_REQUEST` / `INVALID_REQUEST` | `NOT_APPLIED` | same object |

## 5. What the engine does **not** do

Interpret language; resolve references; normalise vocabulary; decide semantic
conflicts (avoid-zone vs. enter, temporal overlap, priority ties, resource
capability); generate clarification questions. Those live in `parsing/`,
`context/` and `validation/`.
