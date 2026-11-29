"""Deterministic mission-state transition engine.

``apply(state, request, validator)`` is a pure function: same inputs, same
``TransitionResult``. It never mutates its inputs (states are frozen) and it is
the **only** code that constructs ``MissionState`` values with
``state_version >= 1`` (DEC-012, enforced by test).

Responsibilities (and non-responsibilities):

* The engine applies a canonical ``UpdateRequest`` **literally**. It does not
  interpret language, resolve references, normalise vocabulary or re-rank
  priorities (DEC-011, DEC-013).
* The engine performs **structural applicability** checks: referenced ids must
  exist, created ids must be fresh, lifecycle transitions must be legal
  (e.g. a cancelled task cannot be modified). Failures are reported as
  ``INVALID_REQUEST`` with a typed ``Conflict`` so nothing invalid can ever be
  committed.
* **Semantic** conflict rules (avoid-zone vs. enter, priority ties, temporal
  overlap, ...) belong to ``validation/`` and are injected as a callable
  (``ValidatorFn``); ``state/`` never imports ``validation/``.
  The engine calls it with the candidate state and commits only on ``VALID``.

Outcome mapping (DEC-010, DEC-014): ``VALID`` + effective change ->
``COMMITTED``; ``VALID`` + no effective change (``NO_OP`` or values already
hold) -> ``NO_CHANGE``; anything else -> ``NOT_APPLIED``. In the last two cases
the input state is returned *as the same object*.
"""

from collections.abc import Callable
from dataclasses import dataclass, field

from pydantic import ValidationError

from missionstate.schema.enums import (
    ConflictType,
    ConstraintStatus,
    TaskStatus,
    TransitionOutcome,
    UpdateOperation,
    ValidationOutcome,
)
from missionstate.schema.ids import (
    CONSTRAINT_PREFIX,
    DEPENDENCY_PREFIX,
    TASK_PREFIX,
    TEMPORAL_PREFIX,
    next_id,
)
from missionstate.schema.mission_state import (
    Constraint,
    Dependency,
    MissionState,
    Resource,
    SpatialEntity,
    SpatialRelation,
    StateMetadata,
    Task,
    TemporalConstraint,
)
from missionstate.schema.transition import StateDiff, TransitionResult
from missionstate.schema.update import (
    VALID_RESULT,
    Conflict,
    UpdatePayload,
    UpdateRequest,
    ValidationResult,
)
from missionstate.state.diff import compute_diff, relation_key

# Structural type of the injected semantic validator. Defined here (not imported
# from validation/) so state/ has no dependency on the rule package; the
# ``validation.Validator`` protocol is compatible with it.
ValidatorFn = Callable[[MissionState, UpdateRequest, MissionState], ValidationResult]


class StructuralError(Exception):
    """A request that cannot be applied to this state without breaking the contract."""

    def __init__(self, conflict_type: ConflictType, detail: str, *subject_ids: str) -> None:
        super().__init__(detail)
        self.conflict = Conflict(type=conflict_type, subject_ids=subject_ids, detail=detail)


def no_validation(
    before: MissionState, request: UpdateRequest, candidate: MissionState
) -> ValidationResult:
    """Default validator: structural checks only (semantic rules come from validation/)."""
    return VALID_RESULT


# --- public API --------------------------------------------------------------


def apply(
    state: MissionState, request: UpdateRequest, validator: ValidatorFn | None = None
) -> TransitionResult:
    """Apply one canonical request to a state. Pure; never raises for invalid requests."""
    if request.resolution is not ValidationOutcome.VALID:
        return _not_applied(
            state, request, request.resolution, request.conflicts, request.clarification
        )

    if request.operation is UpdateOperation.NO_OP:
        return TransitionResult(
            request=request,
            validation=ValidationOutcome.VALID,
            outcome=TransitionOutcome.NO_CHANGE,
            state_before=state,
            state_after=state,
            diff=_empty_diff(state),
        )

    try:
        candidate = _build_candidate(state, request)
    except StructuralError as err:
        return _not_applied(state, request, ValidationOutcome.INVALID_REQUEST, (err.conflict,))

    verdict = (validator or no_validation)(state, request, candidate)
    if verdict.outcome is not ValidationOutcome.VALID:
        return _not_applied(
            state, request, verdict.outcome, verdict.conflicts, verdict.clarification
        )

    diff = compute_diff(state, candidate)
    if diff.is_empty:
        # DEC-014: a valid request whose values already hold does not create a
        # phantom version; the state is returned unchanged (same object).
        return TransitionResult(
            request=request,
            validation=ValidationOutcome.VALID,
            outcome=TransitionOutcome.NO_CHANGE,
            state_before=state,
            state_after=state,
            diff=_empty_diff(state),
        )

    return TransitionResult(
        request=request,
        validation=ValidationOutcome.VALID,
        outcome=TransitionOutcome.COMMITTED,
        state_before=state,
        state_after=candidate,
        diff=diff,
    )


# --- helpers -------------------------------------------------------------------


def _empty_diff(state: MissionState) -> StateDiff:
    return StateDiff(version_before=state.state_version, version_after=state.state_version)


def _not_applied(
    state: MissionState,
    request: UpdateRequest,
    validation: ValidationOutcome,
    conflicts: tuple[Conflict, ...],
    clarification: str | None = None,
) -> TransitionResult:
    return TransitionResult(
        request=request,
        validation=validation,
        conflicts=conflicts,
        clarification=clarification,
        outcome=TransitionOutcome.NOT_APPLIED,
        state_before=state,
        state_after=state,
        diff=_empty_diff(state),
    )


@dataclass
class _Draft:
    """Mutable working copy used only inside ``_build_candidate``."""

    objective: str | None
    tasks: dict[str, Task]
    constraints: dict[str, Constraint]
    entities: dict[str, SpatialEntity]
    relations: dict[str, SpatialRelation]
    temporal: dict[str, TemporalConstraint]
    dependencies: dict[str, Dependency]
    resources: dict[str, Resource]
    created: list[str] = field(default_factory=list)

    @classmethod
    def of(cls, s: MissionState) -> "_Draft":
        return cls(
            objective=s.objective,
            tasks={t.task_id: t for t in s.tasks},
            constraints={c.constraint_id: c for c in s.constraints},
            entities={e.entity_id: e for e in s.spatial_entities},
            relations={relation_key(r): r for r in s.spatial_relations},
            temporal={w.temporal_id: w for w in s.temporal_constraints},
            dependencies={d.dependency_id: d for d in s.dependencies},
            resources={r.resource_id: r for r in s.resources},
        )

    def all_ids(self) -> set[str]:
        return (
            set(self.tasks) | set(self.constraints) | set(self.entities) | set(self.temporal)
            | set(self.dependencies) | set(self.resources)
        )  # fmt: skip

    def fresh(self, explicit: str | None, prefix: str, kind: ConflictType) -> str:
        if explicit is None:
            return next_id(prefix, self.all_ids())
        if explicit in self.all_ids():
            raise StructuralError(kind, f"id {explicit!r} already exists", explicit)
        return explicit

    def require_entity(self, entity_id: str | None, owner: str) -> None:
        if entity_id is not None and entity_id not in self.entities:
            raise StructuralError(
                ConflictType.REFERENCE_CONFLICT,
                f"{owner} targets unknown entity {entity_id!r}",
                entity_id,
            )

    def require_task(self, task_id: str, owner: str) -> Task:
        task = self.tasks.get(task_id)
        if task is None:
            raise StructuralError(
                ConflictType.REFERENCE_CONFLICT,
                f"{owner} references unknown task {task_id!r}",
                task_id,
            )
        return task


def _build_candidate(state: MissionState, request: UpdateRequest) -> MissionState:
    d = _Draft.of(state)
    p = request.payload

    # Order matters only for referential checks: registries first, then objects,
    # then attachments, then changes, removals, overrides.
    _add_entities(d, p)
    _add_relations(d, p)
    _add_tasks(d, p)
    _add_constraints(d, p)
    _add_resources(d, p)
    _add_temporal(d, p)
    _add_dependencies(d, p)
    _change_tasks(d, p)
    _change_constraints(d, p)
    _change_temporal(d, p)
    _remove(d, p)
    _override(d, p)
    if p.objective is not None:
        d.objective = p.objective

    try:
        return MissionState(
            mission_id=state.mission_id,
            state_version=state.state_version + 1,
            objective=d.objective,
            tasks=tuple(d.tasks.values()),
            constraints=tuple(d.constraints.values()),
            spatial_entities=tuple(d.entities.values()),
            spatial_relations=tuple(d.relations.values()),
            temporal_constraints=tuple(d.temporal.values()),
            dependencies=tuple(d.dependencies.values()),
            resources=tuple(d.resources.values()),
            metadata=StateMetadata(
                source_turn_id=request.turn_id, previous_state_version=state.state_version
            ),
        )
    except ValidationError as err:  # safety net: the contract is the last line of defence
        raise StructuralError(
            ConflictType.REFERENCE_CONFLICT, f"candidate state violates the contract: {err}"
        ) from err


def _add_entities(d: _Draft, p: UpdatePayload) -> None:
    for e in p.new_entities:
        d.fresh(e.entity_id, "", ConflictType.SPATIAL_CONFLICT)
        d.entities[e.entity_id] = e
        d.created.append(e.entity_id)


def _add_relations(d: _Draft, p: UpdatePayload) -> None:
    for r in p.new_relations:
        d.require_entity(r.subject_id, "spatial relation")
        d.require_entity(r.object_id, "spatial relation")
        key = relation_key(r)
        if key in d.relations:
            raise StructuralError(ConflictType.SPATIAL_CONFLICT, f"relation already exists: {key}")
        d.relations[key] = r


def _add_tasks(d: _Draft, p: UpdatePayload) -> None:
    for nt in p.new_tasks:
        d.require_entity(nt.target, "new task")
        task_id = d.fresh(nt.task_id, TASK_PREFIX, ConflictType.TASK_CONFLICT)
        d.tasks[task_id] = Task(
            task_id=task_id,
            action=nt.action,
            target=nt.target,
            priority=nt.priority,
            role=nt.role,
            parameters=nt.parameters,
        )
        d.created.append(task_id)


def _add_constraints(d: _Draft, p: UpdatePayload) -> None:
    for nc in p.new_constraints:
        d.require_entity(nc.target, "new constraint")
        cid = d.fresh(nc.constraint_id, CONSTRAINT_PREFIX, ConflictType.CONSTRAINT_CONFLICT)
        d.constraints[cid] = Constraint(
            constraint_id=cid, kind=nc.kind, target=nc.target, parameters=nc.parameters
        )
        d.created.append(cid)


def _add_resources(d: _Draft, p: UpdatePayload) -> None:
    for r in p.new_resources:
        d.fresh(r.resource_id, "", ConflictType.RESOURCE_CONFLICT)
        for tid in r.assigned_task_ids:
            d.require_task(tid, f"resource {r.resource_id!r}")
        d.resources[r.resource_id] = r
        d.created.append(r.resource_id)


def _add_temporal(d: _Draft, p: UpdatePayload) -> None:
    for nw in p.new_temporal:
        if nw.subject_id not in d.tasks and nw.subject_id not in d.constraints:
            raise StructuralError(
                ConflictType.REFERENCE_CONFLICT,
                f"time window references unknown subject {nw.subject_id!r}",
                nw.subject_id,
            )
        wid = d.fresh(nw.temporal_id, TEMPORAL_PREFIX, ConflictType.TEMPORAL_CONFLICT)
        d.temporal[wid] = TemporalConstraint(
            temporal_id=wid, subject_id=nw.subject_id, **nw.window.as_kwargs()
        )
        d.created.append(wid)


def _add_dependencies(d: _Draft, p: UpdatePayload) -> None:
    for nd in p.new_dependencies:
        d.require_task(nd.predecessor_task_id, "dependency")
        d.require_task(nd.successor_task_id, "dependency")
        if nd.predecessor_task_id == nd.successor_task_id:
            raise StructuralError(
                ConflictType.DEPENDENCY_CONFLICT,
                "a task cannot depend on itself",
                nd.predecessor_task_id,
            )
        did = d.fresh(nd.dependency_id, DEPENDENCY_PREFIX, ConflictType.DEPENDENCY_CONFLICT)
        d.dependencies[did] = Dependency(
            dependency_id=did,
            predecessor_task_id=nd.predecessor_task_id,
            successor_task_id=nd.successor_task_id,
        )
        d.created.append(did)


def _change_tasks(d: _Draft, p: UpdatePayload) -> None:
    for ch in p.task_changes:
        task = d.require_task(ch.task_id, "task change")
        if task.status is not TaskStatus.ACTIVE:
            raise StructuralError(
                ConflictType.TASK_CONFLICT,
                f"task {ch.task_id!r} is {task.status.value} and cannot be modified",
                ch.task_id,
            )
        if ch.target is not None:
            d.require_entity(ch.target, f"task {ch.task_id!r}")
        update: dict[str, object] = {}
        if ch.action is not None:
            update["action"] = ch.action
        if ch.target is not None or "target" in ch.clear:
            update["target"] = ch.target
        if ch.priority is not None or "priority" in ch.clear:
            update["priority"] = ch.priority
        if ch.role is not None:
            update["role"] = ch.role
        if ch.status is not None:
            update["status"] = ch.status
        if ch.parameters is not None:
            update["parameters"] = {**task.parameters, **ch.parameters}
        d.tasks[ch.task_id] = task.model_copy(update=update)


def _change_constraints(d: _Draft, p: UpdatePayload) -> None:
    for ch in p.constraint_changes:
        c = d.constraints.get(ch.constraint_id)
        if c is None:
            raise StructuralError(
                ConflictType.REFERENCE_CONFLICT,
                f"constraint change references unknown constraint {ch.constraint_id!r}",
                ch.constraint_id,
            )
        if c.status is not ConstraintStatus.ACTIVE:
            raise StructuralError(
                ConflictType.CONSTRAINT_CONFLICT,
                f"constraint {ch.constraint_id!r} is {c.status.value} and cannot be modified",
                ch.constraint_id,
            )
        if ch.target is not None:
            d.require_entity(ch.target, f"constraint {ch.constraint_id!r}")
        update: dict[str, object] = {}
        if ch.target is not None or ch.clear_target:
            update["target"] = ch.target
        if ch.parameters is not None:
            update["parameters"] = {**c.parameters, **ch.parameters}
        d.constraints[ch.constraint_id] = c.model_copy(update=update)


def _change_temporal(d: _Draft, p: UpdatePayload) -> None:
    for ch in p.temporal_changes:
        w = d.temporal.get(ch.temporal_id)
        if w is None:
            raise StructuralError(
                ConflictType.REFERENCE_CONFLICT,
                f"time window change references unknown window {ch.temporal_id!r}",
                ch.temporal_id,
            )
        d.temporal[ch.temporal_id] = TemporalConstraint(
            temporal_id=w.temporal_id, subject_id=w.subject_id, **ch.window.as_kwargs()
        )


def _remove(d: _Draft, p: UpdatePayload) -> None:
    for rid in p.remove_ids:
        if rid in d.tasks:
            task = d.tasks[rid]
            if task.status is TaskStatus.CANCELLED:
                raise StructuralError(
                    ConflictType.TASK_CONFLICT, f"task {rid!r} is already cancelled", rid
                )
            d.tasks[rid] = task.model_copy(update={"status": TaskStatus.CANCELLED})
        elif rid in d.constraints:
            c = d.constraints[rid]
            if c.status is not ConstraintStatus.ACTIVE:
                raise StructuralError(
                    ConflictType.CONSTRAINT_CONFLICT,
                    f"constraint {rid!r} is already {c.status.value}",
                    rid,
                )
            d.constraints[rid] = c.model_copy(update={"status": ConstraintStatus.CANCELLED})
        elif rid in d.temporal:
            del d.temporal[rid]
        elif rid in d.dependencies:
            del d.dependencies[rid]
        elif rid in d.resources:
            del d.resources[rid]
        elif rid in d.entities:
            raise StructuralError(
                ConflictType.SPATIAL_CONFLICT, "spatial entities are never removed", rid
            )
        else:
            raise StructuralError(
                ConflictType.REFERENCE_CONFLICT, f"cannot remove unknown id {rid!r}", rid
            )
    for rel in p.remove_relations:
        key = relation_key(rel)
        if key not in d.relations:
            raise StructuralError(ConflictType.REFERENCE_CONFLICT, f"unknown relation {key}")
        del d.relations[key]


def _override(d: _Draft, p: UpdatePayload) -> None:
    for oid in p.override_ids:
        c = d.constraints.get(oid)
        if c is None:
            kind = "task" if oid in d.tasks else "unknown object"
            raise StructuralError(
                ConflictType.REFERENCE_CONFLICT,
                f"OVERRIDE target {oid!r} is a {kind}; only active constraints can be overridden",
                oid,
            )
        if c.status is not ConstraintStatus.ACTIVE:
            raise StructuralError(
                ConflictType.CONSTRAINT_CONFLICT,
                f"constraint {oid!r} is already {c.status.value}",
                oid,
            )
        d.constraints[oid] = c.model_copy(update={"status": ConstraintStatus.OVERRIDDEN})
