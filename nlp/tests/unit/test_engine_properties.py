"""Property-style tests: random request sequences must never break engine guarantees.

Uses ``random.Random`` with fixed seeds (no hypothesis dependency yet); every
sequence is fully reproducible from its seed.
"""

import random
from collections.abc import Iterator

import pytest

from missionstate.schema import (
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
    TimeWindow,
    TransitionOutcome,
    UpdateOperation,
    UpdatePayload,
    UpdateRequest,
    ValidationOutcome,
)
from missionstate.state import apply

ENTITIES = tuple(
    SpatialEntity(entity_id=f"Z-{n}", kind=SpatialKind.ZONE, name=f"Zone {n}") for n in "ABCDE"
)


def random_request(rng: random.Random, state: MissionState, turn_id: int) -> UpdateRequest:
    """A syntactically valid request that may or may not be applicable to ``state``."""
    ids = [t.task_id for t in state.tasks] + ["T-99"]  # T-99 is (usually) unknown
    cids = [c.constraint_id for c in state.constraints] + ["C-99"]
    wids = [w.temporal_id for w in state.temporal_constraints] + ["TW-99"]
    targets = [e.entity_id for e in ENTITIES] + [None, "Z-UNKNOWN"]
    op = rng.choice(list(UpdateOperation))
    p: dict[str, object] = {}

    if op is UpdateOperation.ADD:
        p["new_tasks"] = [
            NewTask(
                action=rng.choice(list(TaskAction)),
                target=rng.choice(targets),
                priority=rng.choice([None, 1, 2, 3]),
                role=rng.choice(list(TaskRole)),
            )
            for _ in range(rng.randint(1, 2))
        ]
        if rng.random() < 0.3:
            p["new_constraints"] = [
                NewConstraint(kind=rng.choice(list(ConstraintKind)), target=rng.choice(targets))
            ]
        if rng.random() < 0.3:
            p["new_temporal"] = [
                NewTemporal(
                    subject_id=rng.choice(ids),
                    window=TimeWindow(start_s=0, duration_s=rng.randint(1, 100)),
                )
            ]
        if rng.random() < 0.3:
            p["new_dependencies"] = [
                NewDependency(
                    predecessor_task_id=rng.choice(ids), successor_task_id=rng.choice(ids)
                )
            ]
    elif op is UpdateOperation.MODIFY:
        p["task_changes"] = [
            TaskChange(
                task_id=rng.choice(ids), priority=rng.randint(1, 4), target=rng.choice(targets)
            )
        ]
    elif op is UpdateOperation.REMOVE:
        p["remove_ids"] = [rng.choice(ids + cids + wids)]
    elif op is UpdateOperation.OVERRIDE:
        p["override_ids"] = [rng.choice(cids + ids)]
        if rng.random() < 0.5:
            p["new_tasks"] = [NewTask(action=TaskAction.INSPECT, target=rng.choice(targets))]
    elif op is UpdateOperation.CLARIFY:
        return UpdateRequest(
            turn_id=turn_id,
            operation=op,
            resolution=ValidationOutcome.NEEDS_CLARIFICATION,
            clarification="Which one?",
        )
    return UpdateRequest(turn_id=turn_id, operation=op, payload=UpdatePayload.model_validate(p))


def run(seed: int, turns: int = 40) -> Iterator[tuple[MissionState, UpdateRequest, MissionState]]:
    rng = random.Random(seed)
    state = apply(
        MissionState.empty(f"M-{seed}"),
        UpdateRequest(
            turn_id=1, operation=UpdateOperation.ADD, payload=UpdatePayload(new_entities=ENTITIES)
        ),
    ).state_after
    for turn_id in range(2, turns + 2):
        request = random_request(rng, state, turn_id)
        result = apply(state, request)
        yield state, request, result.state_after
        state = result.state_after


@pytest.mark.parametrize("seed", range(25))
def test_engine_guarantees_under_random_sequences(seed: int) -> None:
    for before, request, after in run(seed):
        result = apply(before, request)
        # determinism: same inputs -> same outputs
        assert result == apply(before, request)
        # mission id preserved; version +1 on commit, identical object otherwise
        assert after.mission_id == before.mission_id
        if result.outcome is TransitionOutcome.COMMITTED:
            assert after.state_version == before.state_version + 1
            assert after.metadata.previous_state_version == before.state_version
            assert after.metadata.source_turn_id == request.turn_id
            assert not result.diff.is_empty
            assert result.diff.version_after == result.diff.version_before + 1
        else:
            assert after is before
            assert result.diff.is_empty
            if result.validation is ValidationOutcome.VALID:
                assert result.outcome is TransitionOutcome.NO_CHANGE  # NO_OP or values already held
        if result.validation is ValidationOutcome.INVALID_REQUEST:
            assert result.conflicts
        # every committed state re-validates against the contract (round trip)
        assert MissionState.model_validate_json(after.model_dump_json()) == after


@pytest.mark.parametrize("seed", range(5))
def test_inputs_are_never_mutated(seed: int) -> None:
    for before, request, _ in run(seed, turns=15):
        snapshot = before.model_dump_json()
        apply(before, request)
        assert before.model_dump_json() == snapshot


@pytest.mark.parametrize("seed", range(5))
def test_ids_are_globally_unique_and_task_ids_never_reused(seed: int) -> None:
    seen_task_ids: set[str] = set()
    for _, _, after in run(seed, turns=30):
        ids = [t.task_id for t in after.tasks] + [c.constraint_id for c in after.constraints]
        ids += [w.temporal_id for w in after.temporal_constraints] + [
            d.dependency_id for d in after.dependencies
        ]
        assert len(ids) == len(set(ids))
        # tasks persist: the set of task ids only ever grows
        current = {t.task_id for t in after.tasks}
        assert seen_task_ids <= current
        seen_task_ids = current


def test_no_op_is_idempotent_everywhere() -> None:
    for before, _, _ in run(3, turns=10):
        r = apply(before, UpdateRequest(turn_id=99, operation=UpdateOperation.NO_OP))
        assert r.outcome is TransitionOutcome.NO_CHANGE and r.state_after is before
