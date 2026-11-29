"""Production ``MissionOrchestrator``: the 8 mandatory scenarios + safety properties."""

import pytest

from missionstate.orchestration import MissionOrchestrator, TurnStatus, UnknownSessionError
from missionstate.parsing import (
    DeterministicMockInterpreter,
    RuleBasedInterpreter,
    ScriptedProvider,
    StructuredOutputInterpreter,
)
from missionstate.schema import ConstraintStatus, TaskStatus, TransitionOutcome, ValidationOutcome


@pytest.fixture
def orch() -> MissionOrchestrator:
    return MissionOrchestrator(RuleBasedInterpreter())


@pytest.fixture
def sid(orch: MissionOrchestrator) -> str:
    return orch.create_session().session_id


def test_s1_add(orch: MissionOrchestrator, sid: str) -> None:
    r = orch.submit(sid, "Survey Zone A.")
    assert r.status is TurnStatus.COMMITTED and r.version_after == 1
    assert r.diff is not None and "T-1" in r.diff.added and "Z-A" in r.diff.added
    assert r.interpretation is not None and r.request is not None


def test_s2_modify_and_s3_contextual_reference(orch: MissionOrchestrator, sid: str) -> None:
    orch.submit(sid, "Survey Zone A.")
    orch.submit(sid, "Patrol Zone B.")
    r = orch.submit(sid, "Make that the highest priority.")
    assert r.status is TurnStatus.COMMITTED and r.resolved_ids == ("T-2",)
    assert next(t for t in orch.state(sid).tasks if t.task_id == "T-2").priority == 1
    r = orch.submit(sid, "Move that one to Zone A.")
    assert r.status is TurnStatus.COMMITTED
    assert next(t for t in orch.state(sid).tasks if t.task_id == "T-2").target == "Z-A"


def test_s4_ambiguity_asks_and_leaves_state_unchanged(orch: MissionOrchestrator, sid: str) -> None:
    orch.submit(sid, "Survey Zone A and patrol Zone B.")
    before = orch.state(sid)
    r = orch.submit(sid, "Move that one to Zone C.")
    assert r.status is TurnStatus.NEEDS_CLARIFICATION
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION
    assert r.transition is TransitionOutcome.NOT_APPLIED
    assert orch.state(sid) is before
    assert "Which task" in r.message
    done = orch.submit(sid, "The patrol.")  # the answer completes the pending instruction
    assert done.status is TurnStatus.COMMITTED


def test_s5_conflict_rejected_and_state_unchanged(orch: MissionOrchestrator, sid: str) -> None:
    orch.submit(sid, "Do not enter Zone Red.")
    before = orch.state(sid)
    r = orch.submit(sid, "Enter Zone Red.")
    assert r.status is TurnStatus.REJECTED_CONFLICT
    assert r.conflicts and r.conflicts[0].type.value == "constraint_conflict"
    assert orch.state(sid) is before and r.version_after == r.version_before


def test_s6_remove_unique_task(orch: MissionOrchestrator, sid: str) -> None:
    orch.submit(sid, "Survey Zone A.")
    orch.submit(sid, "Patrol Zone B.")
    r = orch.submit(sid, "Cancel the survey.")
    assert r.status is TurnStatus.COMMITTED
    tasks = {t.task_id: t.status for t in orch.state(sid).tasks}
    assert tasks == {"T-1": TaskStatus.CANCELLED, "T-2": TaskStatus.ACTIVE}


def test_s7_override_explicitly_supersedes_restriction(orch: MissionOrchestrator, sid: str) -> None:
    orch.submit(sid, "Do not enter Zone Red.")
    assert orch.submit(sid, "Enter Zone Red.").status is TurnStatus.REJECTED_CONFLICT
    r = orch.submit(sid, "Override that restriction.")
    assert r.status is TurnStatus.COMMITTED
    assert orch.state(sid).constraints[0].status is ConstraintStatus.OVERRIDDEN
    assert orch.submit(sid, "Enter Zone Red.").status is TurnStatus.COMMITTED


def test_s8_unsupported_is_not_a_noop(orch: MissionOrchestrator, sid: str) -> None:
    r = orch.submit(sid, "Deploy the ground robots to Zone A.")
    assert r.status is TurnStatus.UNSUPPORTED
    assert r.status is not TurnStatus.NO_CHANGE
    assert orch.state(sid).state_version == 0


def test_unparseable_text_changes_nothing_and_is_recorded(
    orch: MissionOrchestrator, sid: str
) -> None:
    orch.submit(sid, "Survey Zone A.")
    before = orch.state(sid)
    r = orch.submit(sid, "banana")
    assert r.status is TurnStatus.NOT_UNDERSTOOD and r.error is not None
    assert orch.state(sid) is before
    assert len(orch.history(sid)) == 2


@pytest.mark.parametrize("text", ["", "   ", "x" * 1001])
def test_invalid_input_is_rejected(orch: MissionOrchestrator, sid: str, text: str) -> None:
    assert orch.submit(sid, text).status is TurnStatus.NOT_UNDERSTOOD
    assert orch.state(sid).state_version == 0


def test_history_provenance_and_snapshots(orch: MissionOrchestrator, sid: str) -> None:
    orch.submit(sid, "Survey Zone A.")
    orch.submit(sid, "banana")
    orch.submit(sid, "Patrol Zone B.")
    h = orch.history(sid)
    assert [r.turn_id for r in h] == [1, 2, 3]
    assert [r.version_after for r in h] == [1, 1, 2]
    assert orch.state_at(sid, 1).state_version == 1 and len(orch.state_at(sid, 1).tasks) == 1
    assert orch.state(sid).metadata.source_turn_id == 3
    h[0].model_dump_json()  # serializable


def test_sessions_are_isolated(orch: MissionOrchestrator) -> None:
    a, b = orch.create_session().session_id, orch.create_session().session_id
    orch.submit(a, "Survey Zone A.")
    assert orch.state(b).state_version == 0
    assert orch.submit(b, "Make that the highest priority.").status is not TurnStatus.COMMITTED
    with pytest.raises(UnknownSessionError):
        orch.state("nope")


def test_llm_shaped_interpreter_cannot_commit_a_conflict() -> None:
    """Whatever the interpreter says, validation + engine decide (LLM never mutates state)."""
    import json

    out = [
        json.dumps(
            {
                "intent": "instruct",
                "operation": "ADD",
                "items": [
                    {
                        "constraint": "do not enter",
                        "negated": True,
                        "target": {"text": "Zone Red", "kind_hint": "zone", "declared": True},
                    }
                ],
            }
        ),
        json.dumps(
            {
                "intent": "instruct",
                "operation": "ADD",
                "items": [{"action": "enter", "target": {"text": "Zone Red", "kind_hint": "zone"}}],
            }
        ),
    ]
    o = MissionOrchestrator(StructuredOutputInterpreter(ScriptedProvider(out)))
    s = o.create_session().session_id
    assert o.submit(s, "x1").status is TurnStatus.COMMITTED
    assert o.submit(s, "x2").status is TurnStatus.REJECTED_CONFLICT


def test_mock_interpreter_unscripted_text_is_contained() -> None:
    o = MissionOrchestrator(DeterministicMockInterpreter({}))
    s = o.create_session().session_id
    assert o.submit(s, "anything").status is TurnStatus.NOT_UNDERSTOOD
