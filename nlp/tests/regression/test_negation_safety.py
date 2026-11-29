"""A negated instruction must never silently become its positive equivalent.

Two entry points are covered: the rule pipeline end to end, and *hand-written model-shaped
readings* (what an LLM interpreter could emit, including readings that lose the negation).
The latter exercise the deterministic safeguard only; no language model is called.
"""

import pytest

from missionstate.context import ContextResolver
from missionstate.context.negation import is_negated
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

SETUP = (
    "Survey Zone A.",
    "Patrol Zone B.",
    "Use UAV-1 to inspect Zone E.",
    "Do not enter Zone Red.",
)


def mission() -> tuple[MissionOrchestrator, str]:
    o = MissionOrchestrator(RuleBasedInterpreter())
    sid = o.create_session().session_id
    for text in SETUP:
        assert o.submit(sid, text).status is TurnStatus.COMMITTED, text
    return o, sid


@pytest.mark.parametrize(
    "text",
    [
        # negated action verbs
        "Don't patrol Sector A.",
        "Hold off on patrolling Zone C.",
        "Hold off on Zone C.",
        "Do not patrol Zone C.",
        "Never survey Zone C.",
        "Please don't survey Zone C.",
        "Dont patrol Zone C.",
        "Don\u2019t patrol Zone C.",
        "No longer patrol Zone B.",
        "Under no circumstances patrol Zone C.",
        # negated modifications
        "Do not move the survey to Zone C.",
        "Don't prioritize the patrol.",
        "Don't make the patrol the highest priority.",
        "Do not override that restriction.",
        "Don't avoid Zone Red.",
        "Do not stay out of Zone Red.",
        # negated removals
        "Don't cancel the survey.",
        "Do not cancel the patrol.",
        "Don't cancel the existing survey.",
        "Do not remove the survey.",
        # negation with UAV references
        "Don't send UAV-1 to Zone C.",
        "Do not use UAV-2 to survey Zone C.",
        "UAV-2 must not survey Zone C.",
        # negation with geographical references
        "Survey no zone.",
        "Assign UAV-2 to survey Zone C, not Zone D.",
        "Survey Zone C, but do not enter Zone D.",
        "Survey Zone C without entering Zone D.",
        "Survey Zone C except Zone D.",
    ],
)
def test_negated_instruction_never_changes_the_mission(text: str) -> None:
    o, sid = mission()
    before = o.state(sid)
    rec = o.submit(sid, text)
    assert rec.transition is not TransitionOutcome.COMMITTED, rec.message
    assert o.state(sid) == before


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        ("Do not enter Zone Q.", "avoid_zone"),
        ("Never enter Zone Q.", "avoid_zone"),
        ("Don't enter Zone Q.", "avoid_zone"),
        ("Stay out of Zone Q.", "avoid_zone"),
    ],
)
def test_plain_prohibitions_still_become_restrictions(text: str, kind: str) -> None:
    o, sid = mission()
    rec = o.submit(sid, text)
    assert rec.status is TurnStatus.COMMITTED, rec.message
    assert o.state(sid).constraints[-1].kind.value == kind
    assert len(o.state(sid).tasks) == 3


def _resolve(text: str, *items: RawItem, op: UpdateOperation = UpdateOperation.ADD):  # type: ignore[no-untyped-def]
    """Apply a model-shaped reading of ``text`` to a mission that has one survey task."""
    o = MissionOrchestrator(RuleBasedInterpreter())
    sid = o.create_session().session_id
    o.submit(sid, "Survey Zone A.")
    session = o.session(sid).context
    turn = TurnSemantic(turn_id=2, text=text, intent=Intent.INSTRUCT, operation=op, items=items)
    resolution = ContextResolver().resolve(turn, session)
    return session, apply(session.state, resolution.request, validator=RuleValidator())


def _zone(name: str = "Zone Red") -> RawMention:
    return RawMention(text=name, kind_hint="zone", declared=True)


@pytest.mark.parametrize(
    ("text", "item", "op"),
    [
        # the model keeps the negator inside the verb and leaves `negated` false
        (
            "Do not enter Zone Red.",
            RawItem(action="do not enter", target=_zone()),
            UpdateOperation.ADD,
        ),
        # the model drops the negator completely
        ("Do not enter Zone Red.", RawItem(action="enter", target=_zone()), UpdateOperation.ADD),
        ("Don't patrol Zone Red.", RawItem(action="patrol", target=_zone()), UpdateOperation.ADD),
        (
            "Don't cancel the survey.",
            RawItem(action="cancel", reference="the survey"),
            UpdateOperation.REMOVE,
        ),
        (
            "Don't cancel the survey.",
            RawItem(action="cancel", reference="the survey", negated=True),
            UpdateOperation.REMOVE,
        ),
        (
            "Don't cancel the survey.",
            RawItem(action="don't cancel", reference="the survey"),
            UpdateOperation.REMOVE,
        ),
        ("Don't do that one.", RawItem(reference="that one", negated=True), UpdateOperation.MODIFY),
        (
            "Do not move the survey to Zone Red.",
            RawItem(action="move", reference="the survey", target=_zone()),
            UpdateOperation.MODIFY,
        ),
        (
            "Don't avoid Zone Red.",
            RawItem(constraint="avoid", negated=True, target=_zone()),
            UpdateOperation.ADD,
        ),
        (
            "UAV-1 must not survey Zone Red.",
            RawItem(action="survey", target=_zone(), resource="UAV-1"),
            UpdateOperation.ADD,
        ),
    ],
)
def test_model_reading_that_inverts_a_negation_is_blocked(
    text: str, item: RawItem, op: UpdateOperation
) -> None:
    session, result = _resolve(text, item, op=op)
    assert result.outcome is not TransitionOutcome.COMMITTED
    assert result.state_after == session.state


def test_faithful_model_reading_of_a_prohibition_commits_a_restriction() -> None:
    for item in (
        RawItem(constraint="do not enter", negated=True, target=_zone()),
        RawItem(action="do not enter", negated=True, target=_zone()),
        RawItem(action="enter", negated=True, target=_zone()),
    ):
        _, result = _resolve("Do not enter Zone Red.", item)
        assert result.outcome is TransitionOutcome.COMMITTED, item
        assert result.state_after.constraints[0].kind.value == "avoid_zone"
        assert len(result.state_after.tasks) == 1


def test_justified_removal_still_works() -> None:
    session, result = _resolve(
        "We no longer need the Zone A survey; abort it.",
        RawItem(action="abort", reference="it"),
        op=UpdateOperation.REMOVE,
    )
    assert result.outcome is TransitionOutcome.COMMITTED
    assert result.state_after != session.state


def test_negated_answer_does_not_select_the_negated_candidate() -> None:
    o = MissionOrchestrator(RuleBasedInterpreter())
    sid = o.create_session().session_id
    o.submit(sid, "Survey Zone A and patrol Zone B.")
    assert o.submit(sid, "Move that one to Zone C.").status is TurnStatus.NEEDS_CLARIFICATION
    before = o.state(sid)
    rec = o.submit(sid, "not the patrol")
    assert rec.transition is not TransitionOutcome.COMMITTED
    assert o.state(sid) == before


@pytest.mark.parametrize(
    "text",
    [
        "Survey Zone A.",
        "Survey Zone A no later than 10:00.",
        "Stay there no longer than 5 minutes.",
        "We no longer need the Zone A survey; drop it.",
        "Survey Zone North. Nothing else for now.",
    ],
)
def test_benign_wording_is_not_treated_as_negation(text: str) -> None:
    assert not is_negated(text)
