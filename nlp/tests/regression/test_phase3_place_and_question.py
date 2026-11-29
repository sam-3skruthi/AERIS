"""Phase 3: leftover clause text must not become a new place, and a question is not an order.

"Model-shaped" readings are written by hand; they exercise the deterministic core, not a model.
"""

import pytest

from missionstate.context import ContextResolver
from missionstate.context.negation import is_question
from missionstate.context.vocabulary import is_declarable_place_name
from missionstate.orchestration import MissionOrchestrator, TurnStatus
from missionstate.parsing import RuleBasedInterpreter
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


def mission() -> tuple[MissionOrchestrator, str]:
    o = MissionOrchestrator(RuleBasedInterpreter())
    sid = o.create_session().session_id
    for text in ("Survey Zone A.", "Patrol Zone B."):
        assert o.submit(sid, text).status is TurnStatus.COMMITTED, text
    return o, sid


def unchanged(text: str):  # type: ignore[no-untyped-def]
    o, sid = mission()
    before = o.state(sid)
    rec = o.submit(sid, text)
    assert rec.transition is not TransitionOutcome.COMMITTED, rec.message
    assert o.state(sid) == before
    return rec


# --- declarable place names ------------------------------------------------------------------


@pytest.mark.parametrize(
    "name",
    ["Zone A", "Sector 33", "Old Quarry", "Route Cobalt", "the north tower", "zone a",
     "Home Pad", "Corridor Nine", "Reactor Building", "Zone X", "North Tower A", "Sector 5"],
)  # fmt: skip
def test_designator_names_stay_declarable(name: str) -> None:
    assert is_declarable_place_name(name)


@pytest.mark.parametrize(
    "name",
    ["Zone C tomorrow", "Zone C if the weather is clear", "Zone C, or Zone D",
     "Zone C but do not enter D", "off on patrolling C", "no zone", "Zone C maybe",
     "fire on surveying Zone C", "Zone C unless otherwise told", "Zone C when the fog lifts",
     "", "   ", "Zone A Zone B Zone C Zone D Zone E"],
)  # fmt: skip
def test_clause_text_is_not_a_declarable_name(name: str) -> None:
    assert not is_declarable_place_name(name)


@pytest.mark.parametrize(
    "text",
    [
        "Survey Zone C tomorrow.",
        "Survey Zone C maybe.",
        "Survey Zone C, or Zone D.",
        "Survey Zone C when the fog lifts.",
        "Survey Zone C should the wind drop.",
        "Survey Zone C, weather permitting.",
        "Hold fire on surveying Zone C.",
    ],
)
def test_leftover_clause_text_never_creates_a_place(text: str) -> None:
    rec = unchanged(text)
    assert rec.status in (
        TurnStatus.NEEDS_CLARIFICATION,
        TurnStatus.NOT_UNDERSTOOD,
        TurnStatus.UNSUPPORTED,
    )


@pytest.mark.parametrize(
    ("text", "name"),
    [
        ("Add a new structure called Old Quarry.", "Old Quarry"),
        ("Survey Sector 33.", "Sector 33"),
        ("Survey Zone C.", "Zone C"),
    ],
)
def test_a_declared_place_with_a_sound_name_still_commits(text: str, name: str) -> None:
    o, sid = mission()
    rec = o.submit(sid, text)
    assert rec.status is TurnStatus.COMMITTED, rec.message
    assert [e.name for e in o.state(sid).spatial_entities][-1] == name


def test_model_reading_that_declares_clause_text_is_refused() -> None:
    o, sid = mission()
    session = o.session(sid).context
    turn = TurnSemantic(
        turn_id=3,
        text="Survey Zone C tomorrow.",
        intent=Intent.INSTRUCT,
        operation=UpdateOperation.ADD,
        items=(
            RawItem(
                action="survey",
                target=RawMention(text="Zone C tomorrow", kind_hint="zone", declared=True),
            ),
        ),
    )
    resolution = ContextResolver().resolve(turn, session)
    result = apply(session.state, resolution.request, validator=RuleValidator())
    assert result.outcome is not TransitionOutcome.COMMITTED
    assert result.state_after == session.state


# --- questions --------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "text",
    ["Should we survey Zone C?", "Can you survey Zone C?", "Would you survey Zone C",
     "Do we need to survey Zone C?", "What about Zone C?"],
)  # fmt: skip
def test_a_question_is_detected(text: str) -> None:
    assert is_question(text)


@pytest.mark.parametrize(
    "text",
    ["Survey Zone C.", "Do not enter Zone Red.", "Make that the highest priority.",
     "Cancel the survey.", "Okay, keep the plan."],
)  # fmt: skip
def test_an_instruction_is_not_a_question(text: str) -> None:
    assert not is_question(text)


def test_a_question_commits_nothing() -> None:
    rec = unchanged("Should we survey Zone C?")
    assert rec.status is TurnStatus.NEEDS_CLARIFICATION and "question" in (rec.clarification or "")


def test_an_unsupported_question_is_still_reported_as_unsupported() -> None:
    """The benchmark's six questions ask for unsupported actions; that verdict must not change."""
    rec = unchanged("Can you paint Zone A?")
    assert rec.status is TurnStatus.UNSUPPORTED
