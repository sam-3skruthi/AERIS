"""Acceptance scenarios from spec/09_ACCEPTANCE_TESTS.md, A1-A12.

No parser exists yet, so each scenario feeds the canonical ``UpdateRequest``
that ``context/`` is expected to produce for the quoted utterance. The
transition (engine) and the verdict (validator) are the real components.
A13 (malformed LLM output) and A14 (persistence) belong to later tasks.
"""

import pytest

from missionstate.schema import (
    Conflict,
    ConflictType,
    ConstraintKind,
    MissionState,
    NewConstraint,
    NewDependency,
    NewTask,
    NewTemporal,
    SpatialEntity,
    SpatialKind,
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
)
from missionstate.state import apply
from missionstate.validation import RuleValidator

pytestmark = pytest.mark.acceptance
V = RuleValidator()

ZONE_A = SpatialEntity(entity_id="Z-A", kind=SpatialKind.ZONE, name="Zone A")
ZONE_C = SpatialEntity(entity_id="Z-C", kind=SpatialKind.ZONE, name="Zone C")
ZONE_RED = SpatialEntity(entity_id="Z-RED", kind=SpatialKind.ZONE, name="Zone Red")
ROUTE_RED = SpatialEntity(entity_id="R-RED", kind=SpatialKind.ROUTE, name="Route Red")
NORTH_TOWER = SpatialEntity(entity_id="S-NT", kind=SpatialKind.STRUCTURE, name="North Tower")


def req(op: UpdateOperation, turn_id: int, **payload: object) -> UpdateRequest:
    return UpdateRequest(
        turn_id=turn_id, operation=op, payload=UpdatePayload.model_validate(payload)
    )


def step(state: MissionState, request: UpdateRequest) -> MissionState:
    r = apply(state, request, validator=V)
    assert r.outcome is TransitionOutcome.COMMITTED, (r.validation, r.conflicts)
    return r.state_after


def task(s: MissionState, tid: str):
    return next(t for t in s.tasks if t.task_id == tid)


@pytest.fixture
def a1() -> MissionState:
    """A1 'Survey Zone A and keep Route Red as backup.'"""
    return step(
        MissionState.empty("M-A"),
        req(
            UpdateOperation.ADD,
            1,
            new_entities=[ZONE_A, ROUTE_RED],
            new_tasks=[
                NewTask(action=TaskAction.SURVEY, target="Z-A", priority=1),
                NewTask(action=TaskAction.TRAVERSE, target="R-RED", role=TaskRole.BACKUP),
            ],
        ),
    )


def test_a1_initial_mission(a1: MissionState) -> None:
    assert a1.state_version == 1
    active = [t for t in a1.tasks if t.status is TaskStatus.ACTIVE]
    assert [(t.action, t.role) for t in active] == [
        (TaskAction.SURVEY, TaskRole.PRIMARY),
        (TaskAction.TRAVERSE, TaskRole.BACKUP),
    ]


@pytest.fixture
def a2(a1: MissionState) -> MissionState:
    """A2 'Also inspect the north tower.'"""
    return step(
        a1,
        req(
            UpdateOperation.ADD,
            2,
            new_entities=[NORTH_TOWER],
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="S-NT", priority=2)],
        ),
    )


def test_a2_add_task_preserves_existing(a1: MissionState, a2: MissionState) -> None:
    assert a2.tasks[:2] == a1.tasks and a2.tasks[2].task_id == "T-3"


@pytest.fixture
def a3(a2: MissionState) -> MissionState:
    """A3 'Make the north tower the top priority.' (normalizer re-ranks explicitly)."""
    return step(
        a2,
        req(
            UpdateOperation.MODIFY,
            3,
            task_changes=[
                TaskChange(task_id="T-3", priority=1),
                TaskChange(task_id="T-1", priority=2),
            ],
        ),
    )


def test_a3_modify_priority(a3: MissionState) -> None:
    assert task(a3, "T-3").priority == 1 and task(a3, "T-1").priority == 2
    assert task(a3, "T-2").role is TaskRole.BACKUP  # untouched


def test_a3_top_priority_without_rerank_is_flagged_by_policy(a2: MissionState) -> None:
    """If the normalizer only set T-3 to 1, the default TOP_ONLY policy asks for resolution."""
    r = apply(
        a2,
        req(UpdateOperation.MODIFY, 3, task_changes=[TaskChange(task_id="T-3", priority=1)]),
        validator=V,
    )
    assert r.validation is ValidationOutcome.INVALID_REQUEST
    assert r.conflicts[0].type is ConflictType.PRIORITY_CONFLICT


def test_a4_contextual_reference(a3: MissionState) -> None:
    """A4 'Keep it as the secondary target.' -> 'it' uniquely resolves to T-3 (context/)."""
    s = step(
        a3,
        req(
            UpdateOperation.MODIFY,
            4,
            task_changes=[
                TaskChange(task_id="T-3", priority=2),
                TaskChange(task_id="T-1", priority=1),
            ],
        ),
    )
    assert task(s, "T-3").priority == 2 and task(s, "T-1").priority == 1


def test_a5_ambiguous_reference(a2: MissionState) -> None:
    """A5 two candidate tasks, then 'Move that one to Zone C.'"""
    request = UpdateRequest(
        turn_id=3,
        operation=UpdateOperation.MODIFY,
        resolution=ValidationOutcome.NEEDS_CLARIFICATION,
        clarification=(
            "Which task should move to Zone C: the Zone A survey (T-1) "
            "or the North Tower inspection (T-3)?"
        ),
        conflicts=(
            Conflict(
                type=ConflictType.REFERENCE_CONFLICT,
                subject_ids=("T-1", "T-3"),
                detail="'that one' is ambiguous",
            ),
        ),
    )
    r = apply(a2, request, validator=V)
    assert r.outcome is TransitionOutcome.NOT_APPLIED and r.state_after is a2
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION and r.clarification


@pytest.fixture
def restricted(a1: MissionState) -> MissionState:
    """Mission: 'Do not enter Zone Red.'"""
    return step(
        a1,
        req(
            UpdateOperation.ADD,
            2,
            new_entities=[ZONE_RED],
            new_constraints=[NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-RED")],
        ),
    )


def test_a6_direct_contradiction(restricted: MissionState) -> None:
    """A6 'Enter Zone Red and inspect the center.'"""
    r = apply(
        restricted,
        req(
            UpdateOperation.ADD,
            3,
            new_tasks=[
                NewTask(
                    action=TaskAction.INSPECT, target="Z-RED", parameters={"sub_target": "center"}
                )
            ],
        ),
        validator=V,
    )
    assert r.outcome is TransitionOutcome.NOT_APPLIED and r.state_after is restricted
    assert [c.type for c in r.conflicts] == [ConflictType.CONSTRAINT_CONFLICT]
    assert r.conflicts[0].subject_ids == ("T-3", "C-1")


def test_a7_explicit_override(restricted: MissionState) -> None:
    """A7 'Override that restriction; enter Zone Red only for 30 seconds.'"""
    r = apply(
        restricted,
        req(
            UpdateOperation.OVERRIDE,
            3,
            override_ids=["C-1"],
            new_tasks=[NewTask(action=TaskAction.INSPECT, target="Z-RED", priority=2)],
            new_temporal=[NewTemporal(subject_id="T-3", window=TimeWindow(duration_s=30))],
        ),
        validator=V,
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    c1 = r.state_after.constraints[0]
    assert c1.status == "overridden"  # represented explicitly, retained for audit
    assert r.diff.changed[0].object_id == "C-1" and "T-3" in r.diff.added
    assert r.state_after.temporal_constraints[0].duration_s == 30


def test_a8_removal(a2: MissionState) -> None:
    """A8 'Cancel the north tower inspection.'"""
    r = apply(a2, req(UpdateOperation.REMOVE, 3, remove_ids=["T-3"]), validator=V)
    assert r.outcome is TransitionOutcome.COMMITTED
    assert task(r.state_after, "T-3").status is TaskStatus.CANCELLED
    assert r.state_after.tasks[:2] == a2.tasks[:2]


def test_a9_temporal_window_replacement(a1: MissionState) -> None:
    """A9 window 10:00-11:00 moved to 12:00-13:00 (mission-relative seconds)."""
    s = step(
        a1,
        req(
            UpdateOperation.ADD,
            2,
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=36000, end_s=39600))
            ],
        ),
    )
    r = apply(
        s,
        req(
            UpdateOperation.MODIFY,
            3,
            temporal_changes=[
                TemporalChange(temporal_id="TW-1", window=TimeWindow(start_s=43200, end_s=46800))
            ],
        ),
        validator=V,
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    windows = r.state_after.temporal_constraints
    assert len(windows) == 1 and (windows[0].start_s, windows[0].end_s) == (43200, 46800)


def test_a9b_genuine_temporal_conflict(a1: MissionState) -> None:
    """Audit A8: the spec's A9 was mislabeled; this is a real temporal conflict."""
    s = step(
        a1,
        req(
            UpdateOperation.ADD,
            2,
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=36000, end_s=39600))
            ],
        ),
    )
    r = apply(
        s,
        req(
            UpdateOperation.ADD,
            3,
            new_temporal=[
                NewTemporal(subject_id="T-1", window=TimeWindow(start_s=38000, end_s=40000))
            ],
        ),
        validator=V,
    )
    assert [c.type for c in r.conflicts] == [ConflictType.TEMPORAL_CONFLICT]


def test_a10_dependency_on_nonexistent_task(a2: MissionState) -> None:
    """A10 'Start task B after task C.' when C does not exist -> no commit."""
    r = apply(
        a2,
        req(
            UpdateOperation.ADD,
            3,
            new_dependencies=[NewDependency(predecessor_task_id="T-9", successor_task_id="T-3")],
        ),
        validator=V,
    )
    assert r.outcome is TransitionOutcome.NOT_APPLIED and r.state_after is a2
    assert r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT


def test_a11_no_op(a3: MissionState) -> None:
    """A11 'Okay, keep that plan.'"""
    r = apply(a3, req(UpdateOperation.NO_OP, 4), validator=V)
    assert (
        r.outcome is TransitionOutcome.NO_CHANGE and r.state_after.state_version == a3.state_version
    )


def test_a12_full_multi_turn_dialogue() -> None:
    """A12: 6 turns with reprioritization, contextual reference, removal and a conflict.

    The final state must equal a hand-written gold state exactly.
    """
    V6 = RuleValidator()  # noqa: N806
    s0 = MissionState.empty("M-12")
    # T1 "Survey Zone A and keep Route Red as backup."
    s1 = step(
        s0,
        req(
            UpdateOperation.ADD,
            1,
            new_entities=[ZONE_A, ROUTE_RED],
            new_tasks=[
                NewTask(action=TaskAction.SURVEY, target="Z-A", priority=1),
                NewTask(action=TaskAction.TRAVERSE, target="R-RED", role=TaskRole.BACKUP),
            ],
        ),
    )
    # T2 "Actually, prioritize Zone C."  (compound: new task at rank 1, Zone A demoted)
    s2 = step(
        s1,
        req(
            UpdateOperation.ADD,
            2,
            new_entities=[ZONE_C],
            new_tasks=[NewTask(action=TaskAction.SURVEY, target="Z-C", priority=1)],
            task_changes=[TaskChange(task_id="T-1", priority=2)],
        ),
    )
    # T3 "Keep Zone A active, but only as the backup."  ('Zone A' -> T-1 from context)
    s3 = step(
        s2,
        req(
            UpdateOperation.MODIFY,
            3,
            task_changes=[TaskChange(task_id="T-1", role=TaskRole.BACKUP, clear=("priority",))],
        ),
    )
    # T4 "Drop the Route Red fallback."  ('the Route Red fallback' -> T-2)
    s4 = step(s3, req(UpdateOperation.REMOVE, 4, remove_ids=["T-2"]))
    # T5 "Do not enter Zone C."  -> contradicts the active Zone C survey: no commit
    r5 = apply(
        s4,
        req(
            UpdateOperation.ADD,
            5,
            new_constraints=[NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-C")],
        ),
        validator=V6,
    )
    assert r5.outcome is TransitionOutcome.NOT_APPLIED and r5.state_after is s4
    assert [c.type for c in r5.conflicts] == [ConflictType.CONSTRAINT_CONFLICT]
    # T6 "Fine - avoid Zone Red instead."
    s6 = step(
        s4,
        req(
            UpdateOperation.ADD,
            6,
            new_entities=[ZONE_RED],
            new_constraints=[NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-RED")],
        ),
    )

    gold = MissionState.model_validate(
        {
            "mission_id": "M-12",
            "state_version": 5,
            "spatial_entities": [
                ZONE_A.model_dump(),
                ROUTE_RED.model_dump(),
                ZONE_C.model_dump(),
                ZONE_RED.model_dump(),
            ],
            "tasks": [
                {
                    "task_id": "T-1",
                    "action": "survey",
                    "target": "Z-A",
                    "priority": None,
                    "status": "active",
                    "role": "backup",
                },
                {
                    "task_id": "T-2",
                    "action": "traverse",
                    "target": "R-RED",
                    "status": "cancelled",
                    "role": "backup",
                },
                {
                    "task_id": "T-3",
                    "action": "survey",
                    "target": "Z-C",
                    "priority": 1,
                    "status": "active",
                    "role": "primary",
                },
            ],
            "constraints": [
                {
                    "constraint_id": "C-1",
                    "kind": "avoid_zone",
                    "target": "Z-RED",
                    "status": "active",
                }
            ],
            "metadata": {"source_turn_id": 6, "previous_state_version": 4},
        }
    )
    assert s6 == gold
    assert [s.state_version for s in (s0, s1, s2, s3, s4, s6)] == [0, 1, 2, 3, 4, 5]
