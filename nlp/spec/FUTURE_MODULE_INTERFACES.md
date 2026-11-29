# Future Module Interfaces — the `mission-state/v1` contract

_Status: **APPROVED FIELD LIST** (owner review 2026-09-20, DEC-009/010/011).
Frozen once the deterministic engine's acceptance tests pass. Owner: `nlp/`
(ADR-0002)._

## 1. Purpose

The NLP phase ends at a structured mission representation. This document is the
**only** thing later phases (`ml/`, `communication/`, `edge/`, `integration/`)
may depend on from Phase 1. It defines the minimum stable interface and makes
no assumptions about how consumers are implemented.

- Code: `src/missionstate/schema/mission_state.py` (models),
  `schema/ontology.py` (canonical vocabulary), `schema/enums.py` (lifecycle +
  pipeline vocabularies).
- Machine-readable: `spec/schemas/mission_state_v1.schema.json` (generated;
  drift-tested).
- Worked example: `spec/examples/contract_walkthrough.json` (validated by test).

## 2. Layering: raw → canonical → contract (DEC-011)

```
parsing/     raw semantic interpretation     raw_action="scan", raw_target="the north tower"
    ↓
context/     reference resolution +          target → "S-NT"
             canonical normalization         "scan" → TaskAction.survey
    ↓                                        no mapping → ValidationOutcome.UNSUPPORTED_REQUEST
validation/  validity + conflicts            ValidationOutcome + ConflictType[]
    ↓
state/       deterministic transition        MissionState vN → vN+1  (TransitionOutcome)
```

The contract holds **canonical values only** (closed, versioned enums). The
interpreter is *not* limited to the canonical vocabulary: it may emit any raw
concept. A raw concept without a canonical mapping is never silently mapped to
an arbitrary member; it yields an explicit `UNSUPPORTED_REQUEST` outcome.

## 3. Contract shape

```jsonc
{
  "schema_version": "mission-state/v1",           // const
  "mission_id": "M-0001",                          // required
  "state_version": 5,                              // required; 0 = empty; +1 per commit
  "objective": "survey priority zones",            // optional, informational only
  "tasks": [
    { "task_id": "T-3", "action": "inspect", "target": "S-NT", "priority": 1,
      "status": "active", "role": "primary", "parameters": {} }
  ],
  "constraints": [
    { "constraint_id": "C-1", "kind": "avoid_zone", "target": "Z-RED",
      "status": "overridden", "parameters": {} }
  ],
  "spatial_entities": [
    { "entity_id": "Z-RED", "kind": "zone", "name": "Zone Red", "aliases": [], "attributes": {} }
  ],
  "spatial_relations": [
    { "subject_id": "Z-A", "relation": "adjacent_to", "object_id": "Z-C" }
  ],
  "temporal_constraints": [
    { "temporal_id": "TW-1", "subject_id": "T-4", "start_s": null, "end_s": null,
      "duration_s": 30, "absolute_start": null, "absolute_end": null }
  ],
  "dependencies": [
    { "dependency_id": "D-1", "predecessor_task_id": "T-2", "successor_task_id": "T-1" }
  ],
  "resources": [
    { "resource_id": "U-1", "kind": "uav", "name": "UAV-1",
      "capabilities": ["camera"], "assigned_task_ids": ["T-2"] }
  ],
  "metadata": { "source_turn_id": 6, "previous_state_version": 4 }   // informational
}
```

### 3.1 Field reference

| Object | Field | Type | Req. | Semantics |
|---|---|---|---|---|
| MissionState | `schema_version` | const `"mission-state/v1"` | default | contract version |
| | `mission_id` | str | **yes** | session-stable id |
| | `state_version` | int ≥ 0 | **yes** | 0 = empty; each commit +1 |
| | `objective` | str \| null | no | free text; **never authoritative** |
| | `tasks` … `resources` | arrays | no (default `[]`) | see below |
| | `metadata` | StateMetadata | no | provenance; consumers may ignore |
| Task | `task_id` | str | **yes** | globally unique |
| | `action` | `TaskAction` | **yes** | canonical |
| | `target` | entity_id \| null | no | must exist |
| | `priority` | int ≥ 1 \| null | no | rank; 1 = highest; **ties representable** (operator intent); tie policy = validation/ |
| | `status` | `active\|cancelled\|completed` | default active | REMOVE ⇒ cancelled; persists; never reactivated |
| | `role` | `primary\|backup` | default primary | **the only** fallback representation |
| | `parameters` | {str: primitive} | default `{}` | extension point |
| Constraint | `constraint_id` | str | **yes** | |
| | `kind` | `ConstraintKind` | **yes** | canonical |
| | `target` | entity_id \| null | no | |
| | `status` | `active\|overridden\|cancelled` | default active | `overridden` = explicit OVERRIDE applied; kept for audit |
| | `parameters` | {str: primitive} | default `{}` | extension point |
| SpatialEntity | `entity_id`, `kind: SpatialKind`, `name` | | **yes** | symbolic; no geometry |
| | `aliases`, `attributes` | | no | |
| SpatialRelation | `subject_id`, `relation: SpatialRelationKind`, `object_id` | | **yes** | non-reflexive |
| TemporalConstraint | `temporal_id`, `subject_id` (task or constraint) | | **yes** | |
| | `start_s`, `end_s` | int ≥ 0 | no | seconds from mission start (t = 0) |
| | `duration_s` | int ≥ 1 | no | length; see I5 |
| | `absolute_start`, `absolute_end` | tz-aware datetime | no | |
| Dependency | `dependency_id`, `predecessor_task_id`, `successor_task_id` | | **yes** | successor after predecessor |
| Resource | `resource_id`, `kind: ResourceKind`, `name` | | **yes** | |
| | `capabilities`, `assigned_task_ids` | | no | assignments are **operator-stated** ("send UAV-2 to Zone A"); allocation is Phase 3 and never produced by Phase 1 |
| StateMetadata | `source_turn_id`, `previous_state_version` | int \| null | no | informational |

### 3.2 Canonical ontology (`schema/ontology.py`, versioned with the contract)

| Enum | Members |
|---|---|
| `TaskAction` | survey, inspect, patrol, monitor, search, track, deliver, hold, return_to_base, traverse |
| `ConstraintKind` | avoid_zone, stay_within, altitude_limit, speed_limit, no_fly_window, keep_distance, max_duration |
| `SpatialKind` | zone, route, waypoint, structure, area |
| `SpatialRelationKind` | north_of, south_of, east_of, west_of, adjacent_to, inside, contains, near |
| `ResourceKind` | uav, sensor, payload |

Adding a member = additive change + `docs/DECISIONS.md` entry. Removing or
renaming = `mission-state/v2`.

### 3.3 Id convention (engine-generated)

`T-n` task, `C-n` constraint, `TW-n` temporal window, `D-n` dependency, `U-n`
resource, `Z-*` zone, `R-*` route, `W-*` waypoint, `S-*` structure, `A-*` area.
Ids are never reused within a mission.

## 4. Invariants (enforced by the models; every one has a test)

Not an invariant (DEC-013): priority ties. The contract records operator
intent faithfully; tie handling is validation/policy logic, never imposed by
the contract or the engine.

| # | Invariant |
|---|---|
| I1 | `schema_version == "mission-state/v1"`. |
| I2 | `state_version ≥ 0`; a committed transition increases it by exactly 1; `mission_id` never changes. |
| I3 | **Every id is unique across all id-bearing lists** of a state (tasks, constraints, entities, temporal, dependencies, resources). |
| I4 | Referential integrity: `tasks[].target`, `constraints[].target`, `spatial_relations[].*_id` → `spatial_entities`; `dependencies[].*_task_id`, `resources[].assigned_task_ids[]` → `tasks`; `temporal_constraints[].subject_id` → `tasks` ∪ `constraints`. No self-dependency; no reflexive spatial relation. |
| I5 | Temporal windows: at least one bound; **exactly one anchor system** (relative `start_s/end_s` **or** absolute `absolute_start/absolute_end`, never mixed); `duration_s` may accompany either anchor or stand alone, but **excludes `end_s` and `absolute_end`** (at most one terminating boundary); `end ≥ start`; absolute datetimes are timezone-aware; `t = 0` is mission start and relative reasoning never depends on wall-clock time. |
| I6 | Closed schema: unknown fields rejected; ontology fields accept canonical members only; `parameters`/`attributes` values are JSON primitives. |
| I7 | States are immutable values; transitions create new objects. |
| I8 | A turn whose `TransitionOutcome ≠ COMMITTED` leaves the state byte-identical. |

## 5. Pipeline vocabularies (NLP-internal; never inside `MissionState`)

| Enum | Members | Meaning |
|---|---|---|
| `UpdateOperation` | ADD, MODIFY, REMOVE, OVERRIDE, CLARIFY, NO_OP | what the instruction **requests** |
| `ValidationOutcome` | VALID, NEEDS_CLARIFICATION, UNSUPPORTED_REQUEST, INVALID_REQUEST | validity / resolution verdict |
| `ConflictType` | task_conflict, constraint_conflict, priority_conflict, temporal_conflict, spatial_conflict, dependency_conflict, resource_conflict, reference_conflict | **why** a request is invalid |
| `TransitionOutcome` | COMMITTED, NO_CHANGE, NOT_APPLIED | what happened to the state |

Mapping: `VALID` + state-changing op → `COMMITTED`; `VALID` + `NO_OP` →
`NO_CHANGE`; any other validation outcome → `NOT_APPLIED`. `OVERRIDE` is
`VALID` only when the referenced instruction/constraint resolves uniquely and
the turn carries explicit precedence language; otherwise it is
`NEEDS_CLARIFICATION` (unresolved) or `INVALID_REQUEST` (nothing to override).

## 6. What the contract deliberately does **not** contain

Coordinates/geometry (Phase 2+), allocation/paths/schedules (Phase 3), message
formats (Phase 4), deployment profiles (Phase 5), and all NLP session context:
conversation history, pending clarifications, resolution candidates, raw
interpretations, diffs, transition results.

## 7. Worked example

`spec/examples/contract_walkthrough.json` walks one mission through: initial
mission (v0) → first instruction (ADD, v1) → addition (v2) → modification
(MODIFY, v3) → constraint (v4) → contradiction (`INVALID_REQUEST`,
`constraint_conflict`, not applied) → explicit override (OVERRIDE, v5,
constraint kept as `overridden`, 30 s duration-only window) → ambiguous
reference (`NEEDS_CLARIFICATION`, `reference_conflict`) → unsupported request
("deploy ground robots", `UNSUPPORTED_REQUEST`) → acknowledgement (`NO_OP`,
`NO_CHANGE`). `tests/unit/test_contract_walkthrough.py` validates every state
and the outcome mapping.

## 8. Versioning policy

Additive, backwards-compatible changes → same major version + DECISIONS entry.
Removing/renaming/retyping → `mission-state/v2` + ADR. JSON Schema is
regenerated (`uv run python scripts/export_schema.py`) and committed on every
change; the drift test enforces this. History migration across contract
versions is out of scope for Phase 1.

## 9. Consumer guidance

Consume the JSON Schema or the Pydantic model. Treat `objective` and
`metadata` as informational. Only `status == "active"` tasks are executable;
`role == "backup"` tasks execute only under the consumer's fallback policy.
Constraints with `status != "active"` are not in force but are retained for
audit. Never mutate a received state; request changes through Phase 1.
