"""Transactional integrity: failures change nothing; stated qualifiers are never dropped."""

import json
import sqlite3
from pathlib import Path

import pytest

from missionstate.context import ContextResolver
from missionstate.orchestration import MissionOrchestrator, SessionStore, TurnStatus
from missionstate.parsing import RuleBasedInterpreter
from missionstate.parsing.structured import StructuredOutputInterpreter, StructuredPrompt
from missionstate.schema import (
    Intent,
    RawItem,
    RawMention,
    TransitionOutcome,
    TurnSemantic,
    UpdateOperation,
)
from missionstate.state import apply
from missionstate.validation import RuleValidator


def test_failed_persistence_leaves_state_history_and_turn_numbers_unchanged(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    store = SessionStore(tmp_path / "s.sqlite3")
    o = MissionOrchestrator(RuleBasedInterpreter(), store=store)
    sid = o.create_session().session_id
    o.submit(sid, "Survey Zone A.")
    before = o.state(sid)

    def boom(*_: object, **__: object) -> None:
        raise sqlite3.OperationalError("disk is full")

    with monkeypatch.context() as m:
        m.setattr(store, "append_turn", boom)
        with pytest.raises(sqlite3.OperationalError):
            o.submit(sid, "Patrol Zone B.")
    assert o.state(sid) == before
    assert len(o.history(sid)) == 1 and len(o.session(sid).snapshots) == 2
    # a retry works exactly once, and the stored session still restores
    assert o.submit(sid, "Patrol Zone B.").status is TurnStatus.COMMITTED
    assert len(o.state(sid).tasks) == 2
    restored = MissionOrchestrator(RuleBasedInterpreter(), store=store)
    assert restored.state(sid) == o.state(sid)


class _Crashing:
    name = "crashing"

    def interpret(self, *_: object) -> TurnSemantic:
        raise TimeoutError("runtime hung")


def test_unexpected_interpreter_exception_is_recorded_and_changes_nothing() -> None:
    o = MissionOrchestrator(_Crashing())
    sid = o.create_session().session_id
    rec = o.submit(sid, "Survey Zone A.")
    assert rec.status is TurnStatus.ERROR
    assert rec.version_after == 0 and o.state(sid).state_version == 0
    assert len(o.history(sid)) == 1


class _FlakyProvider:
    name = "flaky"

    def __init__(self) -> None:
        self.calls = 0

    def complete(self, prompt: StructuredPrompt) -> str:
        self.calls += 1
        if self.calls == 1:
            return "not json"
        return json.dumps(
            {
                "intent": "instruct",
                "operation": "ADD",
                "items": [
                    {"action": "survey", "target": {"text": "Zone A", "declared": True}}
                ],
            }
        )


def test_retry_after_invalid_output_commits_exactly_once() -> None:
    provider = _FlakyProvider()
    o = MissionOrchestrator(StructuredOutputInterpreter(provider=provider))
    sid = o.create_session().session_id
    rec = o.submit(sid, "Survey Zone A.")
    assert provider.calls == 2 and rec.status is TurnStatus.COMMITTED
    assert o.state(sid).state_version == 1 and len(o.state(sid).tasks) == 1


def _apply_reading(text: str, item: RawItem, op: UpdateOperation):  # type: ignore[no-untyped-def]
    o = MissionOrchestrator(RuleBasedInterpreter())
    sid = o.create_session().session_id
    o.submit(sid, "Survey Zone A.")
    session = o.session(sid).context
    turn = TurnSemantic(turn_id=2, text=text, intent=Intent.INSTRUCT, operation=op, items=(item,))
    resolution = ContextResolver().resolve(turn, session)
    return session, apply(session.state, resolution.request, validator=RuleValidator())


ZONE_B = RawMention(text="Zone B", kind_hint="zone", declared=True)


@pytest.mark.parametrize(
    ("text", "item", "op"),
    [
        (
            "Cancel the survey in 10 minutes.",
            RawItem(action="cancel", reference="the survey", temporal="in 10 minutes"),
            UpdateOperation.REMOVE,
        ),
        (
            "Patrol Zone B after the survey.",
            RawItem(action="patrol", target=ZONE_B, relation="after"),
            UpdateOperation.ADD,
        ),
        (
            "Patrol Zone B after the survey.",
            RawItem(action="patrol", target=ZONE_B, related=RawMention(text="the survey")),
            UpdateOperation.ADD,
        ),
        (
            "Use UAV-1 to patrol Zone B after the survey.",
            RawItem(
                action="patrol", target=ZONE_B, resource="UAV-1", relation="after",
                related=RawMention(text="the survey"),
            ),
            UpdateOperation.ADD,
        ),
    ],
)  # fmt: skip
def test_stated_timing_or_ordering_is_never_silently_dropped(
    text: str, item: RawItem, op: UpdateOperation
) -> None:
    session, result = _apply_reading(text, item, op)
    assert result.outcome is not TransitionOutcome.COMMITTED
    assert result.state_after == session.state
