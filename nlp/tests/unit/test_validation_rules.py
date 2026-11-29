"""One positive (conflict fires) and one negative (valid request not rejected) test per rule.

Candidates are produced by the real engine so the validator sees exactly what
it would see in the pipeline. ``run(state, request)`` = engine + default validator.
"""

from datetime import UTC, datetime

import pytest

from missionstate.schema import (
    ConflictType,
    ConstraintKind,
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
    TaskAction,
    TaskChange,
    TaskRole,
    TimeWindow,
    TransitionOutcome,
    UpdateOperation,
    UpdatePayload,
    UpdateRequest,
    ValidationOutcome,
)
from missionstate.schema.transition import TransitionResult
from missionstate.state import apply
from missionstate.validation import PriorityPolicy, RuleValidator, ValidationConfig

V = RuleValidator()
Z = {n: SpatialEntity(entity_id=f"Z-{n}", kind=SpatialKind.ZONE, name=f"Zone {n}") for n in "ABCR"}


def req(op: UpdateOperation, turn_id: int = 1, **payload: object) -> UpdateRequest:
    return UpdateRequest(
        turn_id=turn_id, operation=op, payload=UpdatePayload.model_validate(payload)
    )


def run(
    state: MissionState, request: UpdateRequest, validator: RuleValidator = V
) -> TransitionResult:
    return apply(state, request, validator=validator)


def committed(
    state: MissionState, request: UpdateRequest, validator: RuleValidator = V
) -> MissionState:
    r = run(state, request, validator)
    assert r.outcome is TransitionOutcome.COMMITTED, r.conflicts
    return r.state_after


def conflict_types(r: TransitionResult) -> list[ConflictType]:
    assert r.outcome is TransitionOutcome.NOT_APPLIED
    assert r.validation is ValidationOutcome.INVALID_REQUEST
    return [c.type for c in r.conflicts]


@pytest.fixture
def base() -> MissionState:
    """Zones A, B, C, R; T-1 survey Z-A p1; C-1 avoid_zone Z-R."""
    return committed(
        MissionState.empty("M-1"),
        req(
            UpdateOperation.ADD,
            new_entities=list(Z.values()),
            new_tasks=[NewTask(action=TaskAction.SURVEY, target="Z-A", priority=1)],
            new_constraints=[NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-R")],
        ),
    )


# --- avoid zone -----------------------------------------------------------------------


@pytest.mark.parametrize(
    "action", [TaskAction.INSPECT, TaskAction.TRAVERSE, TaskAction.SURVEY, TaskAction.PATROL]
)
def test_avoid_zone_blocks_entering_task(base: MissionState, action: TaskAction) -> None:
    r = run(
        base, req(UpdateOperation.ADD, turn_id=2, new_tasks=[NewTask(action=action, target="Z-R")])
    )
    assert conflict_types(r) == [ConflictType.CONSTRAINT_CONFLICT]
    assert r.conflicts[0].subject_ids == ("T-2", "C-1") and r.state_after is base


def test_avoid_zone_blocks_retargeting_into_zone(base: MissionState) -> None:
    r = run(
        base, req(UpdateOperation.MODIFY, task_changes=[TaskChange(task_id="T-1", target="Z-R")])
    )
    assert conflict_types(r) == [ConflictType.CONSTRAINT_CONFLICT]


def test_avoid_zone_via_inside_relation(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_relations=[
                SpatialRelation(
                    subject_id="Z-B", relation=SpatialRelationKind.INSIDE, object_id="Z-R"
                )
            ],
        ),
    )
    r = run(
        s, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B")])
    )
    assert conflict_types(r) == [ConflictType.CONSTRAINT_CONFLICT]
    assert "via" in r.conflicts[0].detail


def test_avoid_zone_negative_other_zone_and_cancelled_constraint(base: MissionState) -> None:
    assert (
        run(
            base,
            req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B")]),
        ).outcome
        is TransitionOutcome.COMMITTED
    )
    s = committed(base, req(UpdateOperation.REMOVE, remove_ids=["C-1"]))
    assert (
        run(
            s,
            req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-R")]),
        ).outcome
        is TransitionOutcome.COMMITTED
    )


def test_pre_existing_conflict_does_not_block_unrelated_turns(base: MissionState) -> None:
    """A state already containing a violation (committed unvalidated) must not get stuck."""
    stuck = apply(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-R")])
    ).state_after
    r = run(
        stuck, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.HOLD, target="Z-B")])
    )
    assert r.outcome is TransitionOutcome.COMMITTED


# --- constraint vs constraint -------------------------------------------------------


def test_contradictory_constraints(base: MissionState) -> None:
    r = run(
        base,
        req(
            UpdateOperation.ADD,
            new_constraints=[NewConstraint(kind=ConstraintKind.STAY_WITHIN, target="Z-R")],
        ),
    )
    assert conflict_types(r) == [ConflictType.CONSTRAINT_CONFLICT]


def test_duplicate_constraint(base: MissionState) -> None:
    r = run(
        base,
        req(
            UpdateOperation.ADD,
            new_constraints=[NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-R")],
        ),
    )
    assert conflict_types(r) == [ConflictType.CONSTRAINT_CONFLICT]


def test_constraint_negative(base: MissionState) -> None:
    r = run(
        base,
        req(
            UpdateOperation.ADD,
            new_constraints=[
                NewConstraint(kind=ConstraintKind.STAY_WITHIN, target="Z-A"),
                NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-B"),
            ],
        ),
    )
    assert r.outcome is TransitionOutcome.COMMITTED


# --- tasks / priority -----------------------------------------------------------------


def test_duplicate_task(base: MissionState) -> None:
    r = run(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.SURVEY, target="Z-A")])
    )
    assert conflict_types(r) == [ConflictType.TASK_CONFLICT]


def test_duplicate_task_negative_backup_role_allowed(base: MissionState) -> None:
    r = run(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[NewTask(action=TaskAction.SURVEY, target="Z-A", role=TaskRole.BACKUP)],
        ),
    )
    assert r.outcome is TransitionOutcome.COMMITTED


def test_priority_top_only_default(base: MissionState) -> None:
    tie_top = req(
        UpdateOperation.ADD,
        new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B", priority=1)],
    )
    assert conflict_types(run(base, tie_top)) == [ConflictType.PRIORITY_CONFLICT]
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B", priority=2)],
        ),
    )
    tie_lower = req(
        UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.PATROL, target="Z-C", priority=2)]
    )
    assert run(s, tie_lower).outcome is TransitionOutcome.COMMITTED  # lower-rank tie tolerated


def test_priority_policies() -> None:
    strict = RuleValidator(config=ValidationConfig(priority_policy=PriorityPolicy.STRICT))
    allow = RuleValidator(config=ValidationConfig(priority_policy=PriorityPolicy.ALLOW_TIES))
    s = committed(
        MissionState.empty("M"),
        req(
            UpdateOperation.ADD,
            new_entities=[Z["A"], Z["B"], Z["C"]],
            new_tasks=[
                NewTask(action=TaskAction.SURVEY, target="Z-A", priority=1),
                NewTask(action=TaskAction.SURVEY, target="Z-B", priority=2),
            ],
        ),
    )
    tie_lower = req(
        UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.PATROL, target="Z-C", priority=2)]
    )
    tie_top = req(
        UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.PATROL, target="Z-C", priority=1)]
    )
    assert conflict_types(run(s, tie_lower, strict)) == [ConflictType.PRIORITY_CONFLICT]
    assert run(s, tie_top, allow).outcome is TransitionOutcome.COMMITTED


def test_priority_negative_backup_and_unranked(base: MissionState) -> None:
    r = run(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[
                NewTask(action=TaskAction.INSPECT, target="Z-B", priority=1, role=TaskRole.BACKUP),
                NewTask(action=TaskAction.PATROL, target="Z-C"),
            ],
        ),
    )
    assert r.outcome is TransitionOutcome.COMMITTED


# --- temporal -----------------------------------------------------------------------


def test_overlapping_windows_same_task(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(start_s=0, end_s=100))],
        ),
    )
    r = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=50, duration_s=100))
            ],
        ),
    )
    assert conflict_types(r) == [ConflictType.TEMPORAL_CONFLICT]
    ok = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(start_s=101, end_s=200))],
        ),
    )
    assert ok.outcome is TransitionOutcome.COMMITTED


def test_replacing_window_is_not_a_conflict(base: MissionState) -> None:
    """A9: MODIFY replaces the window; the old one is gone, so nothing overlaps."""
    from missionstate.schema import TemporalChange

    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=36000, end_s=39600))
            ],
        ),
    )
    r = run(
        s,
        req(
            UpdateOperation.MODIFY,
            temporal_changes=[
                TemporalChange(temporal_id="TW-1", window=TimeWindow(start_s=43200, end_s=46800))
            ],
        ),
    )
    assert r.outcome is TransitionOutcome.COMMITTED and len(r.state_after.temporal_constraints) == 1


def test_no_fly_window(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_constraints=[NewConstraint(constraint_id="C-2", kind=ConstraintKind.NO_FLY_WINDOW)],
            new_temporal=[NewTemporal(subject_id="C-2", window=TimeWindow(start_s=100, end_s=200))],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(start_s=150, end_s=300))],
        ),
    )
    assert conflict_types(bad) == [ConflictType.TEMPORAL_CONFLICT]
    ok = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(start_s=201, end_s=300))],
        ),
    )
    assert ok.outcome is TransitionOutcome.COMMITTED


def test_absolute_windows_compare_and_never_mix_with_relative(base: MissionState) -> None:
    t0 = datetime(2026, 9, 20, 10, tzinfo=UTC)
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_temporal=[
                NewTemporal(
                    subject_id="T-1",
                    window=TimeWindow(absolute_start=t0, absolute_end=t0.replace(hour=11)),
                )
            ],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[
                NewTemporal(
                    subject_id="T-1",
                    window=TimeWindow(absolute_start=t0.replace(minute=30), duration_s=3600),
                )
            ],
        ),
    )
    assert conflict_types(bad) == [ConflictType.TEMPORAL_CONFLICT]
    mixed = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(start_s=0, end_s=10))],
        ),
    )
    assert mixed.outcome is TransitionOutcome.COMMITTED  # incomparable: not flagged (limitation)


def test_dependency_order_vs_windows(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B", priority=2)],
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=500, end_s=600)),
                NewTemporal(subject_id="T-2", window=TimeWindow(start_s=0, end_s=100)),
            ],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_dependencies=[NewDependency(predecessor_task_id="T-1", successor_task_id="T-2")],
        ),
    )
    assert conflict_types(bad) == [ConflictType.TEMPORAL_CONFLICT]
    ok = run(
        s,
        req(
            UpdateOperation.ADD,
            new_dependencies=[NewDependency(predecessor_task_id="T-2", successor_task_id="T-1")],
        ),
    )
    assert ok.outcome is TransitionOutcome.COMMITTED


def test_max_duration(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_constraints=[
                NewConstraint(
                    kind=ConstraintKind.MAX_DURATION, target="Z-A", parameters={"max_s": 60}
                )
            ],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(duration_s=120))],
        ),
    )
    assert conflict_types(bad) == [ConflictType.TEMPORAL_CONFLICT]
    ok = run(
        s,
        req(
            UpdateOperation.ADD,
            new_temporal=[NewTemporal(subject_id="T-1", window=TimeWindow(start_s=0, end_s=60))],
        ),
    )
    assert ok.outcome is TransitionOutcome.COMMITTED


# --- dependencies -----------------------------------------------------------------


def test_dependency_cycle(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[
                NewTask(action=TaskAction.INSPECT, target="Z-B"),
                NewTask(action=TaskAction.PATROL, target="Z-C"),
            ],
            new_dependencies=[
                NewDependency(predecessor_task_id="T-1", successor_task_id="T-2"),
                NewDependency(predecessor_task_id="T-2", successor_task_id="T-3"),
            ],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_dependencies=[NewDependency(predecessor_task_id="T-3", successor_task_id="T-1")],
        ),
    )
    assert conflict_types(bad) == [ConflictType.DEPENDENCY_CONFLICT]
    assert set(bad.conflicts[0].subject_ids) == {"D-1", "D-2", "D-3"}
    ok = run(
        s,
        req(
            UpdateOperation.ADD,
            new_dependencies=[NewDependency(predecessor_task_id="T-1", successor_task_id="T-3")],
        ),
    )
    assert ok.outcome is TransitionOutcome.COMMITTED


def test_dependency_on_cancelled_task_new_dependency(base: MissionState) -> None:
    s = committed(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B")])
    )
    s = committed(s, req(UpdateOperation.REMOVE, remove_ids=["T-2"]))
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_dependencies=[NewDependency(predecessor_task_id="T-2", successor_task_id="T-1")],
        ),
    )
    assert conflict_types(bad) == [ConflictType.DEPENDENCY_CONFLICT]


def test_removing_a_task_others_depend_on_is_flagged(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B")],
            new_dependencies=[NewDependency(predecessor_task_id="T-1", successor_task_id="T-2")],
        ),
    )
    bad = run(s, req(UpdateOperation.REMOVE, remove_ids=["T-1"]))
    assert conflict_types(bad) == [ConflictType.DEPENDENCY_CONFLICT]
    # removing the dependency first, then the task, is fine
    s2 = committed(s, req(UpdateOperation.REMOVE, remove_ids=["D-1"]))
    assert (
        run(s2, req(UpdateOperation.REMOVE, remove_ids=["T-1"])).outcome
        is TransitionOutcome.COMMITTED
    )


# --- resources ----------------------------------------------------------------------


def test_capability_conflict(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.MODIFY,
            task_changes=[
                TaskChange(task_id="T-1", parameters={"requires_capability": "thermal, lidar"})
            ],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_resources=[
                Resource(
                    resource_id="U-1",
                    kind=ResourceKind.UAV,
                    name="UAV-1",
                    capabilities=("thermal",),
                    assigned_task_ids=("T-1",),
                )
            ],
        ),
    )
    assert (
        conflict_types(bad) == [ConflictType.RESOURCE_CONFLICT]
        and "lidar" in bad.conflicts[0].detail
    )
    ok = run(
        s,
        req(
            UpdateOperation.ADD,
            new_resources=[
                Resource(
                    resource_id="U-2",
                    kind=ResourceKind.UAV,
                    name="UAV-2",
                    capabilities=("thermal", "lidar"),
                    assigned_task_ids=("T-1",),
                )
            ],
        ),
    )
    assert ok.outcome is TransitionOutcome.COMMITTED


def test_assignment_to_cancelled_task(base: MissionState) -> None:
    s = committed(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B")])
    )
    s = committed(s, req(UpdateOperation.REMOVE, remove_ids=["T-2"]))
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_resources=[
                Resource(
                    resource_id="U-1", kind=ResourceKind.UAV, name="u", assigned_task_ids=("T-2",)
                )
            ],
        ),
    )
    assert conflict_types(bad) == [ConflictType.RESOURCE_CONFLICT]


def test_double_booking(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B")],
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=0, end_s=100)),
                NewTemporal(subject_id="T-2", window=TimeWindow(start_s=50, end_s=150)),
            ],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_resources=[
                Resource(
                    resource_id="U-1",
                    kind=ResourceKind.UAV,
                    name="u",
                    assigned_task_ids=("T-1", "T-2"),
                )
            ],
        ),
    )
    assert conflict_types(bad) == [ConflictType.RESOURCE_CONFLICT]
    s2 = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-B")],
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=0, end_s=100)),
                NewTemporal(subject_id="T-2", window=TimeWindow(start_s=101, end_s=150)),
            ],
        ),
    )
    ok = run(
        s2,
        req(
            UpdateOperation.ADD,
            new_resources=[
                Resource(
                    resource_id="U-1",
                    kind=ResourceKind.UAV,
                    name="u",
                    assigned_task_ids=("T-1", "T-2"),
                )
            ],
        ),
    )
    assert ok.outcome is TransitionOutcome.COMMITTED


# --- spatial --------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("first", "second"),
    [
        (
            ("Z-A", SpatialRelationKind.NORTH_OF, "Z-B"),
            ("Z-A", SpatialRelationKind.SOUTH_OF, "Z-B"),
        ),
        (
            ("Z-A", SpatialRelationKind.NORTH_OF, "Z-B"),
            ("Z-B", SpatialRelationKind.NORTH_OF, "Z-A"),
        ),
        (("Z-A", SpatialRelationKind.INSIDE, "Z-B"), ("Z-A", SpatialRelationKind.CONTAINS, "Z-B")),
        (("Z-A", SpatialRelationKind.INSIDE, "Z-B"), ("Z-B", SpatialRelationKind.INSIDE, "Z-A")),
    ],
)
def test_contradictory_relations(
    base: MissionState,
    first: tuple[str, SpatialRelationKind, str],
    second: tuple[str, SpatialRelationKind, str],
) -> None:
    rel = lambda t: SpatialRelation(subject_id=t[0], relation=t[1], object_id=t[2])  # noqa: E731
    s = committed(base, req(UpdateOperation.ADD, new_relations=[rel(first)]))
    assert conflict_types(run(s, req(UpdateOperation.ADD, new_relations=[rel(second)]))) == [
        ConflictType.SPATIAL_CONFLICT
    ]


def test_relations_negative_symmetric_and_consistent(base: MissionState) -> None:
    rels = [
        SpatialRelation(subject_id="Z-A", relation=SpatialRelationKind.NORTH_OF, object_id="Z-B"),
        SpatialRelation(subject_id="Z-B", relation=SpatialRelationKind.SOUTH_OF, object_id="Z-A"),
        SpatialRelation(
            subject_id="Z-A", relation=SpatialRelationKind.ADJACENT_TO, object_id="Z-B"
        ),
        SpatialRelation(
            subject_id="Z-B", relation=SpatialRelationKind.ADJACENT_TO, object_id="Z-A"
        ),
        SpatialRelation(subject_id="Z-A", relation=SpatialRelationKind.INSIDE, object_id="Z-C"),
        SpatialRelation(subject_id="Z-C", relation=SpatialRelationKind.CONTAINS, object_id="Z-A"),
    ]
    assert (
        run(base, req(UpdateOperation.ADD, new_relations=rels)).outcome
        is TransitionOutcome.COMMITTED
    )


def test_containment_cycle(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_relations=[
                SpatialRelation(
                    subject_id="Z-A", relation=SpatialRelationKind.INSIDE, object_id="Z-B"
                ),
                SpatialRelation(
                    subject_id="Z-B", relation=SpatialRelationKind.INSIDE, object_id="Z-C"
                ),
            ],
        ),
    )
    bad = run(
        s,
        req(
            UpdateOperation.ADD,
            new_relations=[
                SpatialRelation(
                    subject_id="Z-C", relation=SpatialRelationKind.INSIDE, object_id="Z-A"
                )
            ],
        ),
    )
    assert conflict_types(bad) == [ConflictType.SPATIAL_CONFLICT]


# --- override guard -----------------------------------------------------------------


def test_override_allows_related_superseding_instruction(base: MissionState) -> None:
    r = run(
        base,
        req(
            UpdateOperation.OVERRIDE,
            override_ids=["C-1"],
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-R", priority=2)],
            new_temporal=[NewTemporal(subject_id="T-2", window=TimeWindow(duration_s=30))],
        ),
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    assert r.state_after.constraints[0].status == "overridden"


def test_override_bare_is_allowed(base: MissionState) -> None:
    assert (
        run(base, req(UpdateOperation.OVERRIDE, override_ids=["C-1"])).outcome
        is TransitionOutcome.COMMITTED
    )


def test_override_rejects_unrelated_content(base: MissionState) -> None:
    r = run(
        base,
        req(
            UpdateOperation.OVERRIDE,
            override_ids=["C-1"],
            new_tasks=[NewTask(action=TaskAction.PATROL, target="Z-B")],
        ),
    )
    assert conflict_types(r) == [ConflictType.CONSTRAINT_CONFLICT]
    assert "unrelated" in r.conflicts[0].detail
    r2 = run(
        base,
        req(
            UpdateOperation.OVERRIDE,
            override_ids=["C-1"],
            task_changes=[TaskChange(task_id="T-1", priority=3)],
        ),
    )
    assert conflict_types(r2) == [ConflictType.CONSTRAINT_CONFLICT]


def test_override_untargeted_constraint_permits_any_content(base: MissionState) -> None:
    s = committed(
        base,
        req(
            UpdateOperation.ADD,
            new_constraints=[
                NewConstraint(kind=ConstraintKind.ALTITUDE_LIMIT, parameters={"max_m": 100})
            ],
        ),
    )
    r = run(
        s,
        req(
            UpdateOperation.OVERRIDE,
            override_ids=["C-2"],
            task_changes=[TaskChange(task_id="T-1", parameters={"altitude_m": 200})],
        ),
    )
    assert r.outcome is TransitionOutcome.COMMITTED


def test_no_silent_override_without_precedence(base: MissionState) -> None:
    """The same content as a valid OVERRIDE is rejected when sent as ADD (Q3)."""
    r = run(
        base, req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-R")])
    )
    assert conflict_types(r) == [ConflictType.CONSTRAINT_CONFLICT]


# --- resolution-stage forwarding ---------------------------------------------------


def test_reference_conflict_from_context_is_forwarded(base: MissionState) -> None:
    from missionstate.schema import Conflict

    request = UpdateRequest(
        turn_id=2,
        operation=UpdateOperation.MODIFY,
        resolution=ValidationOutcome.NEEDS_CLARIFICATION,
        clarification="Which task?",
        conflicts=(
            Conflict(
                type=ConflictType.REFERENCE_CONFLICT, subject_ids=("T-1", "T-2"), detail="ambiguous"
            ),
        ),
    )
    verdict = V(base, request, base)
    assert verdict.outcome is ValidationOutcome.NEEDS_CLARIFICATION
    assert verdict.conflicts[0].type is ConflictType.REFERENCE_CONFLICT
    r = run(base, request)
    assert (
        r.validation is ValidationOutcome.NEEDS_CLARIFICATION and r.conflicts == request.conflicts
    )


# --- purity ---------------------------------------------------------------------------


def test_validator_never_mutates_and_is_deterministic(base: MissionState) -> None:
    request = req(UpdateOperation.ADD, new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-R")])
    candidate = apply(base, request).state_after
    before_json, cand_json = base.model_dump_json(), candidate.model_dump_json()
    v1, v2 = V(base, request, candidate), V(base, request, candidate)
    assert v1 == v2
    assert base.model_dump_json() == before_json and candidate.model_dump_json() == cand_json
