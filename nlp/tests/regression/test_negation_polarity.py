"""A prohibition must never be grounded as a positive task or as a removal.

These cases were strict expected failures while the defect was open (full-split runs at commit
2233920 include it; see ``docs/NEGATION_ANALYSIS.md``). They became ordinary regression tests
with the negation fix; the assertions are unchanged. Wider coverage is in
``test_negation_safety.py``.
"""

import pytest

from missionstate.context import ContextResolver, SessionContext
from missionstate.context.vocabulary import (
    ChangeVerb,
    UnsupportedError,
    canonical_action,
    change_verb,
)
from missionstate.schema import (
    Intent,
    MissionState,
    RawItem,
    RawMention,
    TurnSemantic,
    UpdateOperation,
)


def _ground(item: RawItem) -> tuple[str, ...]:
    """Ground one item on an empty mission; return the actions of any new tasks."""
    turn = TurnSemantic(
        turn_id=1, text="t", intent=Intent.INSTRUCT, operation=UpdateOperation.ADD, items=(item,)
    )
    session = SessionContext(state=MissionState(mission_id="M-1", state_version=0))
    request = ContextResolver().resolve(turn, session).request
    return tuple(t.action.value for t in request.payload.new_tasks)


def _zone() -> RawMention:
    return RawMention(text="Zone Red", kind_hint="zone", declared=True)


@pytest.mark.parametrize(
    "phrase", ["do not enter", "don't enter", "never enter", "stay out of", "don't patrol"]
)
def test_negated_phrase_is_not_a_positive_task_action(phrase: str) -> None:
    try:
        action = canonical_action(phrase)
    except UnsupportedError:
        return
    pytest.fail(f"{phrase!r} was mapped to the positive action {action.value!r}")


@pytest.mark.parametrize("phrase", ["don't cancel", "do not remove"])
def test_negated_change_verb_is_not_a_removal(phrase: str) -> None:
    assert change_verb(phrase) is not ChangeVerb.REMOVE


@pytest.mark.parametrize("phrase", ["do not enter", "stay out of"])
def test_unflagged_prohibition_creates_no_task(phrase: str) -> None:
    """The exact shape of the saved readings: phrase in ``action``, ``negated`` left false."""
    try:
        tasks = _ground(RawItem(action=phrase, target=_zone()))
    except UnsupportedError:
        return
    assert tasks == ()


def test_flagged_prohibition_creates_no_task() -> None:
    """Passes on the evaluated code: with ``negated`` set the item takes the constraint path."""
    assert _ground(RawItem(action="do not enter", negated=True, target=_zone())) == ()
