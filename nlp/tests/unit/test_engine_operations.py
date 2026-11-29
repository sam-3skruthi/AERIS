"""Semantics of every operation in the deterministic engine (no validator injected)."""

import pytest

from missionstate.schema import (
    Conflict,
    ConflictType,
    ConstraintChange,
    ConstraintKind,
    ConstraintStatus,
    MissionState,
    NewConstraint,
    NewDependency,
    NewTask,
    NewTemporal,
    Resource,
    ResourceKind,
    SpatialEntity,
    SpatialKind,
    SpatialRelation,
    SpatialRelationKind,
    Task,
    TaskAction,
    TaskChange,
    TaskRole,
    TaskStatus,
    TemporalChange,
    TimeWindow,
    TransitionOutcome,
    UpdateOperation,
    UpdatePayload,
    UpdateRequest,
    ValidationOutcome,
    ValidationResult,
)
from missionstate.state import apply

ZONE_A = SpatialEntity(entity_id="Z-A", kind=SpatialKind.ZONE, name="Zone A")
ZONE_RED = SpatialEntity(entity_id="Z-RED", kind=SpatialKind.ZONE, name="Zone Red")
ROUTE_RED = SpatialEntity(entity_id="R-RED", kind=SpatialKind.ROUTE, name="Route Red")


def req(op: UpdateOperation, turn_id: int = 1, **payload: object) -> UpdateRequest:
    return UpdateRequest(
        turn_id=turn_id, operation=op, payload=UpdatePayload.model_validate(payload)
    )


@pytest.fixture
def base() -> MissionState:
    """v1: T-1 survey Z-A (p1), T-2 traverse R-RED (backup), C-1 avoid Z-RED."""
    r = apply(
        MissionState.empty("M-1"),
        req(
            UpdateOperation.ADD,
            new_entities=[ZONE_A, ROUTE_RED, ZONE_RED],
            new_tasks=[
                NewTask(action=TaskAction.SURVEY, target="Z-A", priority=1),
                NewTask(action=TaskAction.TRAVERSE, target="R-RED", role=TaskRole.BACKUP),
            ],
            new_constraints=[NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-RED")],
        ),
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    return r.state_after


def task(s: MissionState, tid: str) -> Task:
    return next(t for t in s.tasks if t.task_id == tid)


# --- ADD ----------------------------------------------------------------------


def test_add_assigns_ids_and_increments_version(base: MissionState) -> None:
    assert base.state_version == 1
    assert [t.task_id for t in base.tasks] == ["T-1", "T-2"]
    assert base.constraints[0].constraint_id == "C-1"
    assert base.metadata.source_turn_id == 1 and base.metadata.previous_state_version == 0


def test_add_second_batch_continues_numbering(base: MissionState) -> None:
    r = apply(
        base, req(UpdateOperation.ADD, turn_id=2, new_tasks=[NewTask(action=TaskAction.PATROL)])
    )
    assert r.state_after.tasks[-1].task_id == "T-3"
    assert r.diff.added == ("T-3",)


def test_add_with_explicit_id_and_attachments(base: MissionState) -> None:
    r = apply(
        base,
        req(
            UpdateOperation.ADD,
            turn_id=2,
            new_tasks=[NewTask(task_id="T-9", action=TaskAction.INSPECT, target="Z-A")],
            new_temporal=[NewTemporal(subject_id="T-9", window=TimeWindow(duration_s=30))],
            new_dependencies=[NewDependency(predecessor_task_id="T-1", successor_task_id="T-9")],
            new_relations=[
                SpatialRelation(
                    subject_id="Z-A", relation=SpatialRelationKind.NEAR, object_id="Z-RED"
                )
            ],
            new_resources=[
                Resource(
                    resource_id="U-1",
                    kind=ResourceKind.UAV,
                    name="UAV-1",
                    assigned_task_ids=("T-9",),
                )
            ],
        ),
    )
    s = r.state_after
    assert r.outcome is TransitionOutcome.COMMITTED
    assert (
        s.temporal_constraints[0].temporal_id == "TW-1" and s.dependencies[0].dependency_id == "D-1"
    )
    assert set(r.diff.added) == {"T-9", "TW-1", "D-1", "U-1", "relation:Z-A:near:Z-RED"}


def test_add_duplicate_explicit_id_is_task_conflict(base: MissionState) -> None:
    r = apply(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(task_id="T-1", action=TaskAction.HOLD)])
    )
    assert r.validation is ValidationOutcome.INVALID_REQUEST
    assert r.conflicts[0].type is ConflictType.TASK_CONFLICT
    assert r.state_after is base


def test_add_unknown_target_is_reference_conflict(base: MissionState) -> None:
    r = apply(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.SURVEY, target="Z-C")])
    )
    assert r.conflicts == (
        Conflict(
            type=ConflictType.REFERENCE_CONFLICT,
            subject_ids=("Z-C",),
            detail="new task targets unknown entity 'Z-C'",
        ),
    )


def test_add_temporal_to_unknown_subject_is_reference_conflict(base: MissionState) -> None:
    r = apply(
        base,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-7", window=TimeWindow(start_s=0))],
        ),
    )
    assert r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT


# --- MODIFY -------------------------------------------------------------------


def test_modify_changes_only_named_fields(base: MissionState) -> None:
    r = apply(
        base,
        req(
            UpdateOperation.MODIFY,
            turn_id=2,
            task_changes=[TaskChange(task_id="T-1", priority=2, parameters={"alt": 50})],
        ),
    )
    t1 = task(r.state_after, "T-1")
    assert (t1.priority, t1.action, t1.target, t1.parameters) == (
        2,
        TaskAction.SURVEY,
        "Z-A",
        {"alt": 50},
    )
    assert task(r.state_after, "T-2") == task(base, "T-2")
    assert r.diff.changed[0].object_id == "T-1"
    assert {c.path for c in r.diff.changed[0].changes} == {"priority", "parameters"}


def test_modify_merges_parameters_and_clears_fields(base: MissionState) -> None:
    s = apply(
        base,
        req(UpdateOperation.MODIFY, task_changes=[TaskChange(task_id="T-1", parameters={"a": 1})]),
    ).state_after
    s = apply(
        s,
        req(
            UpdateOperation.MODIFY,
            task_changes=[TaskChange(task_id="T-1", parameters={"b": 2}, clear=("priority",))],
        ),
    ).state_after
    t1 = task(s, "T-1")
    assert t1.parameters == {"a": 1, "b": 2} and t1.priority is None


def test_modify_does_not_rerank_ties_are_representable(base: MissionState) -> None:
    """DEC-013: the engine applies literally; T-1 keeps priority 1, T-2 also gets 1."""
    r = apply(
        base, req(UpdateOperation.MODIFY, task_changes=[TaskChange(task_id="T-2", priority=1)])
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    assert [t.priority for t in r.state_after.tasks] == [1, 1]


def test_modify_replaces_time_window_without_duplicate(base: MissionState) -> None:
    s = apply(
        base,
        req(
            UpdateOperation.ADD,
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=36000, end_s=39600))
            ],
        ),
    ).state_after
    r = apply(
        s,
        req(
            UpdateOperation.MODIFY,
            temporal_changes=[
                TemporalChange(temporal_id="TW-1", window=TimeWindow(start_s=43200, end_s=46800))
            ],
        ),
    )
    assert len(r.state_after.temporal_constraints) == 1
    assert (
        r.state_after.temporal_constraints[0].start_s,
        r.state_after.temporal_constraints[0].end_s,
    ) == (43200, 46800)


def test_modify_constraint_and_objective(base: MissionState) -> None:
    r = apply(
        base,
        req(
            UpdateOperation.MODIFY,
            objective="survey",
            constraint_changes=[ConstraintChange(constraint_id="C-1", parameters={"margin_m": 50})],
        ),
    )
    assert r.state_after.objective == "survey" and r.diff.objective is not None
    assert r.state_after.constraints[0].parameters == {"margin_m": 50}


def test_modify_cancelled_task_is_task_conflict(base: MissionState) -> None:
    s = apply(base, req(UpdateOperation.REMOVE, remove_ids=["T-1"])).state_after
    r = apply(s, req(UpdateOperation.MODIFY, task_changes=[TaskChange(task_id="T-1", priority=3)]))
    assert r.validation is ValidationOutcome.INVALID_REQUEST
    assert r.conflicts[0].type is ConflictType.TASK_CONFLICT and r.state_after is s


def test_modify_unknown_task_is_reference_conflict(base: MissionState) -> None:
    r = apply(
        base, req(UpdateOperation.MODIFY, task_changes=[TaskChange(task_id="T-42", priority=3)])
    )
    assert r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT


# --- REMOVE -------------------------------------------------------------------


def test_remove_task_cancels_and_keeps_it(base: MissionState) -> None:
    r = apply(base, req(UpdateOperation.REMOVE, turn_id=2, remove_ids=["T-1"]))
    assert task(r.state_after, "T-1").status is TaskStatus.CANCELLED
    assert len(r.state_after.tasks) == 2
    assert r.diff.removed == () and r.diff.changed[0].changes[0].path == "status"


def test_remove_constraint_cancels_it(base: MissionState) -> None:
    r = apply(base, req(UpdateOperation.REMOVE, remove_ids=["C-1"]))
    assert r.state_after.constraints[0].status is ConstraintStatus.CANCELLED


def test_remove_window_dependency_resource_deletes(base: MissionState) -> None:
    s = apply(
        base,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(duration_s=5))],
            new_dependencies=[NewDependency(predecessor_task_id="T-2", successor_task_id="T-1")],
            new_resources=[Resource(resource_id="U-1", kind=ResourceKind.UAV, name="u")],
        ),
    ).state_after
    r = apply(s, req(UpdateOperation.REMOVE, remove_ids=["TW-1", "D-1", "U-1"]))
    assert (
        r.state_after.temporal_constraints == ()
        and r.state_after.dependencies == ()
        and r.state_after.resources == ()
    )
    assert set(r.diff.removed) == {"TW-1", "D-1", "U-1"}


def test_remove_relation(base: MissionState) -> None:
    rel = SpatialRelation(subject_id="Z-A", relation=SpatialRelationKind.NEAR, object_id="Z-RED")
    s = apply(base, req(UpdateOperation.ADD, new_relations=[rel])).state_after
    r = apply(s, req(UpdateOperation.REMOVE, remove_relations=[rel]))
    assert r.state_after.spatial_relations == () and r.diff.removed == ("relation:Z-A:near:Z-RED",)


def test_remove_already_cancelled_is_task_conflict(base: MissionState) -> None:
    s = apply(base, req(UpdateOperation.REMOVE, remove_ids=["T-1"])).state_after
    r = apply(s, req(UpdateOperation.REMOVE, remove_ids=["T-1"]))
    assert r.conflicts[0].type is ConflictType.TASK_CONFLICT


def test_remove_entity_or_unknown_rejected(base: MissionState) -> None:
    assert (
        apply(base, req(UpdateOperation.REMOVE, remove_ids=["Z-A"])).conflicts[0].type
        is ConflictType.SPATIAL_CONFLICT
    )
    assert (
        apply(base, req(UpdateOperation.REMOVE, remove_ids=["X-1"])).conflicts[0].type
        is ConflictType.REFERENCE_CONFLICT
    )


def test_removed_task_id_is_never_reused(base: MissionState) -> None:
    s = apply(base, req(UpdateOperation.REMOVE, remove_ids=["T-2"])).state_after
    r = apply(
        s, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.TRAVERSE, target="R-RED")])
    )
    assert r.state_after.tasks[-1].task_id == "T-3"
    assert task(r.state_after, "T-2").status is TaskStatus.CANCELLED


# --- OVERRIDE -----------------------------------------------------------------


def test_override_marks_constraint_and_applies_payload(base: MissionState) -> None:
    r = apply(
        base,
        req(
            UpdateOperation.OVERRIDE,
            turn_id=6,
            override_ids=["C-1"],
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-RED", priority=2)],
            new_temporal=[NewTemporal(subject_id="T-3", window=TimeWindow(duration_s=30))],
        ),
    )
    s = r.state_after
    assert r.outcome is TransitionOutcome.COMMITTED
    assert s.constraints[0].status is ConstraintStatus.OVERRIDDEN  # kept for audit
    assert task(s, "T-3").target == "Z-RED" and s.temporal_constraints[0].duration_s == 30


def test_override_of_non_active_constraint_is_constraint_conflict(base: MissionState) -> None:
    s = apply(base, req(UpdateOperation.OVERRIDE, override_ids=["C-1"])).state_after
    r = apply(s, req(UpdateOperation.OVERRIDE, override_ids=["C-1"]))
    assert r.conflicts[0].type is ConflictType.CONSTRAINT_CONFLICT


def test_override_of_task_or_unknown_is_reference_conflict(base: MissionState) -> None:
    for oid in ("T-1", "C-9"):
        r = apply(base, req(UpdateOperation.OVERRIDE, override_ids=[oid]))
        assert r.validation is ValidationOutcome.INVALID_REQUEST
        assert r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT


# --- CLARIFY / NO_OP / resolution outcomes ------------------------------------


def test_clarify_is_not_applied_and_returns_question(base: MissionState) -> None:
    r = apply(
        base,
        UpdateRequest(
            turn_id=2,
            operation=UpdateOperation.CLARIFY,
            resolution=ValidationOutcome.NEEDS_CLARIFICATION,
            clarification="Which zone?",
        ),
    )
    assert (r.outcome, r.validation, r.clarification) == (
        TransitionOutcome.NOT_APPLIED, ValidationOutcome.NEEDS_CLARIFICATION, "Which zone?"
    )  # fmt: skip
    assert r.state_after is base and r.diff.is_empty


def test_unsupported_request_is_not_applied(base: MissionState) -> None:
    r = apply(
        base,
        UpdateRequest(
            turn_id=2,
            operation=UpdateOperation.ADD,
            resolution=ValidationOutcome.UNSUPPORTED_REQUEST,
            unsupported_concepts=("deploy ground robots",),
        ),
    )
    assert r.validation is ValidationOutcome.UNSUPPORTED_REQUEST and r.state_after is base


def test_no_op_leaves_version_unchanged(base: MissionState) -> None:
    r = apply(base, req(UpdateOperation.NO_OP, turn_id=2))
    assert r.outcome is TransitionOutcome.NO_CHANGE
    assert r.state_after is base and r.state_after.state_version == 1


def test_modify_to_current_values_is_no_change_not_phantom_version(base: MissionState) -> None:
    """DEC-014: T-1 already has priority 1; re-stating it must not bump the version."""
    r = apply(
        base,
        req(
            UpdateOperation.MODIFY, turn_id=2, task_changes=[TaskChange(task_id="T-1", priority=1)]
        ),
    )
    assert r.outcome is TransitionOutcome.NO_CHANGE and r.validation is ValidationOutcome.VALID
    assert r.state_after is base and r.diff.is_empty


# --- validator injection --------------------------------------------------------


def test_injected_validator_can_reject_candidate(base: MissionState) -> None:
    """Semantic rules live outside the engine; the engine honours their verdict."""

    def avoid_zone_rule(
        before: MissionState, request: UpdateRequest, candidate: MissionState
    ) -> ValidationResult:
        active_avoid = {
            c.target
            for c in candidate.constraints
            if c.kind is ConstraintKind.AVOID_ZONE and c.status is ConstraintStatus.ACTIVE
        }
        offenders = [
            t.task_id
            for t in candidate.tasks
            if t.status is TaskStatus.ACTIVE and t.target in active_avoid
        ]
        if offenders:
            return ValidationResult(
                outcome=ValidationOutcome.INVALID_REQUEST,
                conflicts=(
                    Conflict(
                        type=ConflictType.CONSTRAINT_CONFLICT,
                        subject_ids=tuple(offenders),
                        detail="enters avoided zone",
                    ),
                ),
            )
        return ValidationResult(outcome=ValidationOutcome.VALID)

    bad = req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-RED")])
    r = apply(base, bad, validator=avoid_zone_rule)
    assert (
        r.outcome is TransitionOutcome.NOT_APPLIED
        and r.conflicts[0].type is ConflictType.CONSTRAINT_CONFLICT
    )
    assert r.state_after is base

    # Same request after an explicit OVERRIDE of C-1 passes the same rule.
    overridden = apply(
        base, req(UpdateOperation.OVERRIDE, override_ids=["C-1"]), validator=avoid_zone_rule
    ).state_after
    assert apply(overridden, bad, validator=avoid_zone_rule).outcome is TransitionOutcome.COMMITTED


def test_validator_sees_candidate_not_before(base: MissionState) -> None:
    seen: dict[str, int] = {}

    def spy(
        before: MissionState, request: UpdateRequest, candidate: MissionState
    ) -> ValidationResult:
        seen["before"], seen["candidate"] = before.state_version, candidate.state_version
        return ValidationResult(outcome=ValidationOutcome.VALID)

    apply(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.HOLD)]), validator=spy
    )
    assert seen == {"before": 1, "candidate": 2}


def test_validator_not_called_for_structural_failures_or_no_op(base: MissionState) -> None:
    calls: list[int] = []

    def spy(
        before: MissionState, request: UpdateRequest, candidate: MissionState
    ) -> ValidationResult:
        calls.append(request.turn_id)
        return ValidationResult(outcome=ValidationOutcome.VALID)

    apply(
        base,
        req(
            UpdateOperation.MODIFY, turn_id=1, task_changes=[TaskChange(task_id="T-42", priority=1)]
        ),
        validator=spy,
    )
    apply(base, req(UpdateOperation.NO_OP, turn_id=2), validator=spy)
    assert calls == []
