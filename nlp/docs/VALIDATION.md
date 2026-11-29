# Validation — rules and architecture (Task 2)

Code: `src/missionstate/validation/` — `protocol.py` (interface), `context.py`
(`RuleContext`, config, temporal helpers), `rules/*.py` (pure rules),
`validator.py` (`RuleValidator`, `validate`).

## 1. Architecture

```
state.apply(before, request, validator=RuleValidator())
        │
        ├─ 1. resolution ≠ VALID  → NOT_APPLIED (validator forwards request.conflicts/clarification)
        ├─ 2. NO_OP               → NO_CHANGE
        ├─ 3. engine builds candidate; structural failure → INVALID_REQUEST
        ├─ 4. validator(before, request, candidate) → ValidationResult      ◄── this package
        └─ 5. VALID → COMMITTED (or NO_CHANGE if no effective change)
```

- **Pure and read-only.** A rule is `RuleContext -> Iterable[Conflict]`. Rules
  read `before`, `request`, `candidate`, `config`; nothing is mutated (tested).
- **Injected, not imported.** `state/` defines a structural callable type
  (`ValidatorFn`); `validation/` provides `Validator` (Protocol) and
  `RuleValidator`. `state/` never imports `validation/`; the boundary test
  enforces it.
- **Deterministic.** Fixed rule order ⇒ fixed conflict order; duplicates
  removed; same inputs ⇒ identical verdict.
- **Touched-only reporting.** A conflict is reported only if at least one of
  its subjects was created/changed/removed/overridden by *this* request
  (`RuleContext.touched`, derived from the engine diff). Pre-existing
  violations never block unrelated later turns (tested).
- **Verdict.** Any conflict ⇒ `INVALID_REQUEST` with the full conflict list;
  otherwise `VALID`. `NEEDS_CLARIFICATION` / `UNSUPPORTED_REQUEST` originate in
  `context/` and are forwarded unchanged (with their `reference_conflict`s).
- **Configurable policy.** `ValidationConfig(priority_policy=TOP_ONLY)`;
  policies `STRICT | TOP_ONLY | ALLOW_TIES` (DEC-013: policy, not contract).

## 2. Rules (fixed order)

| # | Rule | `ConflictType` | Fires when | Does **not** fire when |
|---|---|---|---|---|
| 1 | `override_guard_rule` | constraint_conflict | `OVERRIDE` targets a non-active/unknown constraint; or the payload carries content unrelated to the overridden constraints' targets (used as a generic MODIFY/ADD) | bare override; related superseding instruction; overridden constraint has no target (global) |
| 2 | `avoid_zone_rule` | constraint_conflict | an active task targets a zone (directly or via `inside`/`contains` chain) under an active `avoid_zone` | constraint cancelled/overridden; other zone; task cancelled |
| 3 | `contradictory_constraints_rule` | constraint_conflict | active `avoid_zone(Z)` + active `stay_within(Z)` | different zones |
| 4 | `duplicate_constraint_rule` | constraint_conflict | two active constraints with same kind + target | different kind or target |
| 5 | `duplicate_task_rule` | task_conflict | two active tasks with same action + target + role | different role (primary vs backup) |
| 6 | `priority_policy_rule` | priority_conflict | active primary tasks share a rank, per policy (`TOP_ONLY`: only the best rank) | backup/cancelled/unranked tasks; `ALLOW_TIES` |
| 7 | `overlapping_windows_rule` | temporal_conflict | two windows on one subject overlap | replaced window (MODIFY); disjoint; incomparable (unanchored/mixed) |
| 8 | `no_fly_window_rule` | temporal_conflict | an active task's window overlaps an active `no_fly_window`'s window | disjoint |
| 9 | `dependency_order_vs_windows_rule` | temporal_conflict | successor's window ends before predecessor's starts | consistent order |
| 10 | `max_duration_rule` | temporal_conflict | task window longer than active `max_duration.parameters.max_s` (targeted or global) | within limit; no comparable length |
| 11 | `dependency_cycle_rule` | dependency_conflict | dependency graph has a cycle (all edges reported) | acyclic |
| 12 | `dependency_on_inactive_task_rule` | dependency_conflict | a (new) dependency involves a cancelled/completed task, or a task with dependents is removed | dependency removed first |
| 13 | `capability_rule` | resource_conflict | assigned resource lacks a capability in the task's `parameters.requires_capability` (comma-separated) | capabilities cover requirements |
| 14 | `assignment_to_inactive_task_rule` | resource_conflict | resource assigned to a cancelled/completed task | active task |
| 15 | `double_booking_rule` | resource_conflict | one resource on two active tasks with overlapping windows | disjoint windows |
| 16 | `contradictory_relations_rule` | spatial_conflict | `north_of(A,B)` vs `south_of(A,B)` or `north_of(B,A)`; `inside(A,B)` vs `contains(A,B)` or `inside(B,A)` | symmetric/consistent pairs |
| 17 | `containment_cycle_rule` | spatial_conflict | `inside` cycle of length ≥ 3 | 2-cycles (rule 16 owns them) |
| — | forwarded | reference_conflict | arrives on `UpdateRequest.conflicts` from `context/` with `NEEDS_CLARIFICATION` | — |

Engine-owned structural failures (DEC-015) also use the taxonomy:
unknown id → `reference_conflict`; duplicate id / illegal lifecycle → the
object's `<kind>_conflict`; entity removal → `spatial_conflict`.

## 3. OVERRIDE guard (DEC-008 Q3, DEC-016) — both halves

1. **No silent override:** a plain `ADD`/`MODIFY` that violates an active
   constraint is rejected by rule 2 (`constraint_conflict`).
2. **Explicit override is scoped:** `OVERRIDE` must name resolved, active
   constraints, and everything it carries must concern those constraints'
   targets; unrelated content is rejected by rule 1. The overridden constraint
   is retained with `status=overridden`.

## 4. Known limitations

**Not flight feasibility (DEC-022).** All rules are symbolic mission-semantics
checks over what the operator has stated and what is recorded in the state.
`VALID` ≠ physically flyable; a conflict ≠ physically impossible. Avoid-zone
and spatial rules see only symbolic relations (`inside`, `north_of`, ...) —
a geometrically crossing path is invisible to Phase 1.

- Symbolic only: `stay_within` is not enforced against tasks (no geometry, no
  negative relations); `keep_distance`, `altitude_limit`, `speed_limit` have no
  rule (their semantics need numeric parameters + execution context).
- Relative and absolute windows are never compared (by design, Q6); windows
  with only a duration or only a start are treated as incomparable.
- Capability requirements live in a primitive extension field
  (`requires_capability`), pending a typed field if the dataset needs one.
- No rule generates clarification questions; clarification wording is a
  `context/`/clarifier concern.
- Duplicate-task and duplicate-constraint detection is exact-match only
  (same action/target/role or kind/target).

## 5. Tests

`tests/unit/test_validation_rules.py` — positive + negative per rule, policy
variants, touched-only behaviour, forwarding, purity/determinism.
`tests/acceptance/test_spec09_scenarios.py` — A1–A12 (marker `acceptance`),
A12 compared against a hand-written gold state.
`tests/integration/test_walkthrough_replay.py` — full pipeline with the real
validator reproducing every gold state of the spec walkthrough.
