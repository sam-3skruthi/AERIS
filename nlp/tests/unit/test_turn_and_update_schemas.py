"""Schema tests for TurnSemantic (raw), UpdateRequest (canonical), ValidationResult."""

import pytest
from pydantic import ValidationError

from missionstate.schema import (
    Conflict,
    ConflictType,
    ConstraintChange,
    ConstraintKind,
    Intent,
    NewConstraint,
    NewTask,
    RawItem,
    RawMention,
    TaskAction,
    TaskChange,
    TaskStatus,
    TimeWindow,
    TurnSemantic,
    UpdateOperation,
    UpdatePayload,
    UpdateRequest,
    ValidationOutcome,
    ValidationResult,
)

# --- TurnSemantic (raw, open vocabulary) -------------------------------------


def test_turn_semantic_accepts_open_vocabulary() -> None:
    """Raw fields are free text: 'scan' and 'deploy ground robots' are representable."""
    t = TurnSemantic(
        turn_id=1,
        text="Scan Zone A, then deploy the ground robots.",
        intent=Intent.INSTRUCT,
        operation=UpdateOperation.ADD,
        items=(
            RawItem(action="scan", target=RawMention(text="Zone A", kind_hint="zone")),
            RawItem(action="deploy ground robots"),
        ),
        confidence=0.8,
    )
    assert [i.action for i in t.items] == ["scan", "deploy ground robots"]
    assert TurnSemantic.model_validate_json(t.model_dump_json()) == t


def test_turn_semantic_has_no_mission_state_ids() -> None:
    """Grounding is context/'s job: the raw schema exposes no id fields."""
    fields = (
        set(RawItem.model_fields) | set(RawMention.model_fields) | set(TurnSemantic.model_fields)
    )
    assert not {f for f in fields if f.endswith("_id") and f != "turn_id"}


@pytest.mark.parametrize(
    "kw",
    [
        {"operation": UpdateOperation.NO_OP, "items": (RawItem(action="x"),)},
        {"operation": UpdateOperation.ADD, "items": ()},
        {"operation": UpdateOperation.CLARIFY, "needs_clarification": False},
        {
            "operation": UpdateOperation.ADD,
            "items": (RawItem(action="x"),),
            "clarification_reason": "?",
        },
    ],
)
def test_turn_semantic_consistency_rules(kw: dict[str, object]) -> None:
    base: dict[str, object] = {"turn_id": 1, "text": "t", "intent": Intent.INSTRUCT}
    with pytest.raises(ValidationError):
        TurnSemantic.model_validate(base | kw)


def test_raw_item_must_express_something() -> None:
    with pytest.raises(ValidationError, match="expresses nothing"):
        RawItem()
    assert RawItem(negated=True).negated


# --- UpdateRequest (canonical) -------------------------------------------------


def _req(op: UpdateOperation, **payload: object) -> UpdateRequest:
    return UpdateRequest(turn_id=1, operation=op, payload=UpdatePayload.model_validate(payload))


def test_canonical_vocabulary_enforced() -> None:
    with pytest.raises(ValidationError):
        NewTask.model_validate({"action": "scan"})
    with pytest.raises(ValidationError):
        NewConstraint.model_validate({"kind": "fallback_route"})


@pytest.mark.parametrize(
    ("op", "payload"),
    [
        (UpdateOperation.ADD, {"new_tasks": [NewTask(action=TaskAction.SURVEY)]}),
        (UpdateOperation.MODIFY, {"task_changes": [TaskChange(task_id="T-1", priority=1)]}),
        (UpdateOperation.MODIFY, {"objective": "new objective"}),
        (  # compound: create + demote in one turn
            UpdateOperation.ADD,
            {
                "new_tasks": [NewTask(action=TaskAction.SURVEY, priority=1)],
                "task_changes": [TaskChange(task_id="T-1", priority=2)],
            },
        ),
        (UpdateOperation.REMOVE, {"remove_ids": ["T-1"]}),
        (
            UpdateOperation.OVERRIDE,
            {"override_ids": ["C-1"], "new_tasks": [NewTask(action=TaskAction.INSPECT)]},
        ),
        (UpdateOperation.NO_OP, {}),
    ],
)
def test_operation_payload_consistency_accepts(
    op: UpdateOperation, payload: dict[str, object]
) -> None:
    assert _req(op, **payload).operation is op


@pytest.mark.parametrize(
    ("op", "payload"),
    [
        (UpdateOperation.ADD, {}),
        (
            UpdateOperation.ADD,
            {"task_changes": [TaskChange(task_id="T-1", priority=1)]},
        ),  # no addition
        (UpdateOperation.MODIFY, {"new_tasks": [NewTask(action=TaskAction.SURVEY)]}),
        (UpdateOperation.MODIFY, {"remove_ids": ["T-1"]}),
        (UpdateOperation.REMOVE, {"remove_ids": ["T-1"], "objective": "x"}),
        (UpdateOperation.OVERRIDE, {"new_tasks": [NewTask(action=TaskAction.SURVEY)]}),
        (UpdateOperation.OVERRIDE, {"override_ids": ["C-1"], "remove_ids": ["T-1"]}),
        (UpdateOperation.NO_OP, {"objective": "x"}),
    ],
)
def test_operation_payload_consistency_rejects(
    op: UpdateOperation, payload: dict[str, object]
) -> None:
    with pytest.raises(ValidationError, match="inconsistent with operation"):
        _req(op, **payload)


def test_clarify_requires_needs_clarification_resolution() -> None:
    with pytest.raises(ValidationError):
        UpdateRequest(turn_id=1, operation=UpdateOperation.CLARIFY)
    r = UpdateRequest(
        turn_id=1,
        operation=UpdateOperation.CLARIFY,
        resolution=ValidationOutcome.NEEDS_CLARIFICATION,
        clarification="Which zone?",
    )
    assert r.payload.is_empty


def test_unsupported_requires_concepts_and_invalid_is_not_a_resolution() -> None:
    with pytest.raises(ValidationError, match="unsupported raw concepts"):
        UpdateRequest(
            turn_id=1,
            operation=UpdateOperation.ADD,
            resolution=ValidationOutcome.UNSUPPORTED_REQUEST,
        )
    with pytest.raises(ValidationError, match="decided by validation"):
        UpdateRequest(
            turn_id=1, operation=UpdateOperation.ADD, resolution=ValidationOutcome.INVALID_REQUEST
        )


def test_non_valid_resolution_relaxes_payload_rules() -> None:
    """An unresolved MODIFY may carry no payload; the engine will not apply it anyway."""
    r = UpdateRequest(
        turn_id=7,
        operation=UpdateOperation.MODIFY,
        resolution=ValidationOutcome.NEEDS_CLARIFICATION,
        clarification="Which task: T-3 or T-4?",
    )
    assert r.payload.is_empty


def test_task_change_lifecycle_rules() -> None:
    with pytest.raises(ValidationError, match="changes nothing"):
        TaskChange(task_id="T-1")
    with pytest.raises(ValidationError, match="R7"):
        TaskChange(task_id="T-1", status=TaskStatus.CANCELLED)
    with pytest.raises(ValidationError, match="both set and cleared"):
        TaskChange(task_id="T-1", priority=2, clear=("priority",))
    assert TaskChange(task_id="T-1", status=TaskStatus.COMPLETED).status is TaskStatus.COMPLETED
    with pytest.raises(ValidationError, match="changes nothing"):
        ConstraintChange(constraint_id="C-1")


def test_time_window_shares_contract_invariant() -> None:
    with pytest.raises(ValidationError, match="duration_s excludes"):
        TimeWindow(start_s=0, end_s=5, duration_s=5)
    assert TimeWindow(duration_s=30).as_kwargs()["duration_s"] == 30


# --- ValidationResult -------------------------------------------------------------


def test_validation_result_consistency() -> None:
    with pytest.raises(ValidationError, match="cannot carry conflicts"):
        ValidationResult(
            outcome=ValidationOutcome.VALID,
            conflicts=(Conflict(type=ConflictType.TASK_CONFLICT, detail="x"),),
        )
    with pytest.raises(ValidationError, match="requires at least one conflict"):
        ValidationResult(outcome=ValidationOutcome.INVALID_REQUEST)
    with pytest.raises(ValidationError, match="requires a clarification"):
        ValidationResult(outcome=ValidationOutcome.NEEDS_CLARIFICATION)
    ok = ValidationResult(
        outcome=ValidationOutcome.INVALID_REQUEST,
        conflicts=(
            Conflict(type=ConflictType.CONSTRAINT_CONFLICT, subject_ids=("C-1",), detail="x"),
        ),
    )
    assert ok.conflicts[0].type == "constraint_conflict"
    assert ConstraintKind.AVOID_ZONE == "avoid_zone"
