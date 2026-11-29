"""Replay spec/examples/contract_walkthrough.json through the real engine.

The walkthrough's ``state_after`` values were written by hand *before* the
engine existed. This test hand-writes the canonical ``UpdateRequest`` for each
turn (the job of the future ``context/`` normalizer) and requires the engine to
reproduce every gold state exactly, and every outcome/validation/conflict label.

The real rule validator (``validation/``) is injected, so this test covers the
full deterministic pipeline: canonical request -> engine -> validator -> result.
"""

import json
from pathlib import Path
from typing import Any

import pytest

from missionstate.schema import (
    Conflict,
    ConflictType,
    ConstraintKind,
    MissionState,
    NewConstraint,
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
from missionstate.validation import RuleValidator

WALKTHROUGH = (
    Path(__file__).resolve().parents[2] / "spec" / "examples" / "contract_walkthrough.json"
)


avoid_zone_validator = RuleValidator()


def canonical_requests() -> dict[int, UpdateRequest]:
    """What context/ is expected to produce for each walkthrough turn."""
    P = UpdatePayload  # noqa: N806
    return {
        1: UpdateRequest(
            turn_id=1,
            operation=UpdateOperation.ADD,
            payload=P(
                new_entities=(
                    SpatialEntity(entity_id="Z-A", kind=SpatialKind.ZONE, name="Zone A"),
                    SpatialEntity(
                        entity_id="R-RED",
                        kind=SpatialKind.ROUTE,
                        name="Route Red",
                        aliases=("red corridor",),
                    ),
                ),
                new_tasks=(
                    NewTask(action=TaskAction.SURVEY, target="Z-A", priority=1),
                    NewTask(action=TaskAction.TRAVERSE, target="R-RED", role=TaskRole.BACKUP),
                ),
            ),
        ),
        2: UpdateRequest(
            turn_id=2,
            operation=UpdateOperation.ADD,
            payload=P(
                new_entities=(
                    SpatialEntity(entity_id="S-NT", kind=SpatialKind.STRUCTURE, name="North Tower"),
                ),
                new_tasks=(NewTask(action=TaskAction.INSPECT, target="S-NT", priority=2),),
            ),
        ),
        3: UpdateRequest(
            turn_id=3,
            operation=UpdateOperation.MODIFY,
            payload=P(
                task_changes=(
                    TaskChange(task_id="T-3", priority=1),
                    TaskChange(task_id="T-1", priority=2),
                )
            ),
        ),
        4: UpdateRequest(
            turn_id=4,
            operation=UpdateOperation.ADD,
            payload=P(
                new_entities=(
                    SpatialEntity(entity_id="Z-RED", kind=SpatialKind.ZONE, name="Zone Red"),
                ),
                new_constraints=(NewConstraint(kind=ConstraintKind.AVOID_ZONE, target="Z-RED"),),
            ),
        ),
        5: UpdateRequest(
            turn_id=5,
            operation=UpdateOperation.ADD,
            payload=P(
                new_tasks=(
                    NewTask(
                        action=TaskAction.INSPECT,
                        target="Z-RED",
                        parameters={"sub_target": "center"},
                    ),
                )
            ),
        ),
        6: UpdateRequest(
            turn_id=6,
            operation=UpdateOperation.OVERRIDE,
            payload=P(
                override_ids=("C-1",),
                new_tasks=(
                    NewTask(
                        action=TaskAction.INSPECT,
                        target="Z-RED",
                        priority=3,
                        parameters={"sub_target": "center"},
                    ),
                ),
                new_temporal=(NewTemporal(subject_id="T-4", window=TimeWindow(duration_s=30)),),
            ),
        ),
        7: UpdateRequest(
            turn_id=7,
            operation=UpdateOperation.MODIFY,
            resolution=ValidationOutcome.NEEDS_CLARIFICATION,
            clarification=(
                "Which task should move to Zone A: the North Tower inspection (T-3) "
                "or the Zone Red inspection (T-4)?"
            ),
            conflicts=(
                Conflict(
                    type=ConflictType.REFERENCE_CONFLICT,
                    subject_ids=("T-3", "T-4"),
                    detail="'that one' has two recent candidate antecedents",
                ),
            ),
        ),
        8: UpdateRequest(
            turn_id=8,
            operation=UpdateOperation.ADD,
            resolution=ValidationOutcome.UNSUPPORTED_REQUEST,
            unsupported_concepts=("deploy ground robots",),
        ),
        9: UpdateRequest(turn_id=9, operation=UpdateOperation.NO_OP),
    }


@pytest.fixture(scope="module")
def walkthrough() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(WALKTHROUGH.read_text(encoding="utf-8"))
    return data


def test_engine_reproduces_every_gold_state_and_label(walkthrough: dict[str, Any]) -> None:
    requests = canonical_requests()
    state = MissionState.model_validate(walkthrough["initial_state"])
    history = [state]

    for turn in walkthrough["turns"]:
        tid = turn["turn_id"]
        result = apply(state, requests[tid], validator=avoid_zone_validator)

        assert result.operation.value == turn["interpretation"]["operation"], f"turn {tid}"
        assert result.validation.value == turn["validation_outcome"], f"turn {tid}"
        assert result.outcome.value == turn["transition_outcome"], f"turn {tid}"
        assert [c.type.value for c in result.conflicts] == [c["type"] for c in turn["conflicts"]], (
            f"turn {tid}"
        )
        assert result.clarification == turn.get("clarification"), f"turn {tid}"

        if result.outcome is TransitionOutcome.COMMITTED:
            gold = MissionState.model_validate(turn["state_after"])
            assert result.state_after == gold, f"turn {tid}: engine state differs from gold"
            history.append(result.state_after)
        else:
            assert turn["state_after"] == "unchanged"
            assert result.state_after is state

        state = result.state_after

    assert [s.state_version for s in history] == [0, 1, 2, 3, 4, 5]
    assert len({s.mission_id for s in history}) == 1


def test_replay_is_deterministic(walkthrough: dict[str, Any]) -> None:
    def run() -> list[str]:
        state = MissionState.model_validate(walkthrough["initial_state"])
        out = []
        for tid, request in canonical_requests().items():
            r = apply(state, request, validator=avoid_zone_validator)
            out.append(f"{tid}:{r.outcome}:{r.state_after.model_dump_json()}")
            state = r.state_after
        return out

    assert run() == run()
