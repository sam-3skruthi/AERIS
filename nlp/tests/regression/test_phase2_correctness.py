"""Phase 2: UAV identity, conditions and replacements, qualifier preservation, backup priority.

"Model-shaped" readings are written by hand: they exercise the deterministic core, not a model.
"""

import pytest

from missionstate.context import ContextResolver
from missionstate.context.negation import is_conditional
from missionstate.context.resources import UavRoster
from missionstate.orchestration import MissionOrchestrator, SessionStore, TurnStatus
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

ROSTER = UavRoster(("UAV-1", "UAV-2", "UAV-3"))


def mission(roster: UavRoster | None = ROSTER) -> tuple[MissionOrchestrator, str]:
    o = MissionOrchestrator(RuleBasedInterpreter(), uav_roster=roster)
    sid = o.create_session().session_id
    for text in ("Survey Zone A.", "Patrol Zone B."):
        assert o.submit(sid, text).status is TurnStatus.COMMITTED
    return o, sid


def unchanged(text: str, roster: UavRoster | None = ROSTER):  # type: ignore[no-untyped-def]
    o, sid = mission(roster)
    before = o.state(sid)
    rec = o.submit(sid, text)
    assert rec.transition is not TransitionOutcome.COMMITTED, rec.message
    assert o.state(sid) == before
    return rec


def reading(text: str, item: RawItem, op: UpdateOperation = UpdateOperation.ADD, roster=None):  # type: ignore[no-untyped-def]
    o, sid = mission()
    session = o.session(sid).context
    turn = TurnSemantic(turn_id=9, text=text, intent=Intent.INSTRUCT, operation=op, items=(item,))
    resolution = ContextResolver(uav_roster=roster).resolve(turn, session)
    result = apply(session.state, resolution.request, validator=RuleValidator())
    return session.state, result


ZONE_C = RawMention(text="Zone C", kind_hint="zone", declared=True)

# --- A. UAV identity -----------------------------------------------------------------------


@pytest.mark.parametrize("name", ["UAV-1", "uav 2", "UAV3"])
def test_registered_uav_is_accepted_under_its_registered_name(name: str) -> None:
    o, sid = mission()
    rec = o.submit(sid, f"Use {name} to survey Zone C.")
    assert rec.status is TurnStatus.COMMITTED, rec.message
    assert o.state(sid).resources[0].name in ROSTER.names


def test_unknown_uav_asks_and_creates_nothing() -> None:
    rec = unchanged("Use UAV-99 to survey Zone C.")
    assert rec.status is TurnStatus.NEEDS_CLARIFICATION
    assert "UAV-99" in (rec.clarification or "") and "UAV-1" in (rec.clarification or "")


@pytest.mark.parametrize(
    "name",
    ["5 minutes", "10:00", "at 10:00", "this one", "that", "banana", "drone banana",
     "UAV-5-minutes", "UAV-1 survey", "the thermal drone", "the drone", "UAV"],
)  # fmt: skip
@pytest.mark.parametrize("roster", [None, ROSTER])
def test_non_identifiers_never_become_a_uav(name: str, roster: UavRoster | None) -> None:
    before, result = reading(
        f"Put {name} on the survey.",
        RawItem(resource=name, reference="the survey", extra={"kind": "uav"}),
        roster=roster,
    )
    assert result.outcome is not TransitionOutcome.COMMITTED
    assert result.state_after == before


def test_ambiguous_roster_is_rejected_at_configuration_time() -> None:
    with pytest.raises(ValueError, match="same identifier"):
        UavRoster(("UAV-1", "uav 1"))
    with pytest.raises(ValueError, match="not a UAV identifier"):
        UavRoster(("banana",))


def test_language_cannot_register_a_new_uav() -> None:
    rec = unchanged("Add a new UAV called UAV-9.")
    assert rec.status is TurnStatus.UNSUPPORTED


def test_roster_is_stored_with_the_session_and_used_on_restore(tmp_path) -> None:  # type: ignore[no-untyped-def]
    store = SessionStore(tmp_path / "r.sqlite3")
    a = MissionOrchestrator(RuleBasedInterpreter(), store=store, uav_roster=ROSTER)
    sid = a.create_session().session_id
    a.submit(sid, "Survey Zone A.")
    assert a.submit(sid, "Use UAV-9 to survey Zone C.").status is TurnStatus.NEEDS_CLARIFICATION
    # a restart with a different roster must replay the session under its own roster
    b = MissionOrchestrator(
        RuleBasedInterpreter(), store=store, uav_roster=UavRoster(("UAV-9",))
    )
    assert b.state(sid) == a.state(sid)
    assert b.submit(sid, "Use UAV-9 to survey Zone C.").status is TurnStatus.NEEDS_CLARIFICATION


# --- B. conditions and replacements --------------------------------------------------------


@pytest.mark.parametrize(
    "text",
    [
        "Survey Zone C if the weather is clear.",
        "Do not enter Zone D unless cleared.",
        "Cancel the survey unless the operator objects.",
        "Do not cancel the task unless the operator confirms.",
        "Survey Zone C provided that UAV-1 is free.",
        "Survey Zone C once the operator confirms.",
        "Instead of patrolling Zone B, survey Zone C.",
        "Survey Zone C rather than patrolling Zone B.",
        "Survey Zone C but do not enter Zone D.",
    ],
)
def test_conditions_replacements_and_mixed_clauses_commit_nothing(text: str) -> None:
    unchanged(text)


@pytest.mark.parametrize(
    "item",
    [
        RawItem(action="survey", target=ZONE_C),  # model silently drops the condition
        RawItem(constraint="avoid", target=ZONE_C),
    ],
)
def test_model_reading_that_drops_a_condition_is_blocked(item: RawItem) -> None:
    before, result = reading("Survey Zone C if it is clear.", item)
    assert result.outcome is not TransitionOutcome.COMMITTED and result.state_after == before


@pytest.mark.parametrize(
    "text",
    [
        "When that is done, return to Base Camp by 11:00.",
        "Do the Old Quarry inspection only once the Lagoon Area survey.",
        "Hold the Sea Bridge inspection until after the Zone S patrol is done.",
    ],
)
def test_task_ordering_wording_is_not_a_condition(text: str) -> None:
    assert not is_conditional(text)


# --- C. qualifiers -------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("item", "op"),
    [
        # the audited unsafe commit: "5 minutes" as a UAV, time window and verb dropped
        (RawItem(action="schedule", reference="the survey", temporal="at 10:00",
                 resource="5 minutes"), UpdateOperation.ADD),
        # the same dropping with a perfectly valid UAV name
        (RawItem(reference="the survey", temporal="at 10:00", resource="UAV-1"),
         UpdateOperation.ADD),
        (RawItem(reference="the survey", priority="top priority", resource="UAV-1"),
         UpdateOperation.ADD),
        (RawItem(action="run", reference="the survey", resource="UAV-1"), UpdateOperation.ADD),
        (RawItem(constraint="avoid", target=ZONE_C, resource="UAV-1"), UpdateOperation.ADD),
        (RawItem(constraint="avoid", target=ZONE_C, priority="2"), UpdateOperation.ADD),
        (RawItem(action="cancel", reference="the survey", priority="2"), UpdateOperation.REMOVE),
        (RawItem(action="prioritize", reference="the survey", priority="second"),
         UpdateOperation.MODIFY),
        (RawItem(action="prioritize", reference="the survey", temporal="at 10:00"),
         UpdateOperation.MODIFY),
        (RawItem(action="survey", target=ZONE_C, reference="that"), UpdateOperation.ADD),
        (RawItem(relation="after", related=RawMention(text="the patrol"), reference="the survey",
                 temporal="at 10:00"), UpdateOperation.MODIFY),
    ],
)  # fmt: skip
def test_a_stated_field_that_would_be_ignored_blocks_the_commit(
    item: RawItem, op: UpdateOperation
) -> None:
    before, result = reading("Revise the survey.", item, op)
    assert result.outcome is not TransitionOutcome.COMMITTED, result.diff
    assert result.state_after == before


@pytest.mark.parametrize(
    "temporal",
    ["at 10:00", "from 10:00 to 11:00", "for 5 minutes", "by 11:00", "at 10:00 for 5 minutes"],
)
def test_supported_time_phrases_are_preserved_on_new_tasks(temporal: str) -> None:
    item = RawItem(action="survey", target=ZONE_C, temporal=temporal)
    _, result = reading("Survey Zone C.", item)
    assert result.outcome is TransitionOutcome.COMMITTED
    assert len(result.state_after.temporal_constraints) == 1


# --- D. priority on backups ----------------------------------------------------------------


def test_ranking_an_existing_backup_task_still_works_as_in_benchmark_gold() -> None:
    o, sid = mission()
    assert o.submit(sid, "Watch Zone C as backup.").status is TurnStatus.COMMITTED
    rec = o.submit(sid, "Make Zone C the top priority.")
    assert rec.status is TurnStatus.COMMITTED, rec.message
    assert o.state(sid).tasks[-1].priority == 1


def test_priority_on_a_new_backup_task_is_reported_not_dropped() -> None:
    rec = unchanged("Watch Zone C as backup, top priority.")
    assert rec.status is TurnStatus.UNSUPPORTED and "backup" in rec.message


@pytest.mark.parametrize(
    "item",
    [
        RawItem(action="make", reference="the survey", role="backup", priority="top priority"),
    ],
)
def test_priority_together_with_demotion_to_backup_is_refused(item: RawItem) -> None:
    before, result = reading("Revise the survey.", item, UpdateOperation.MODIFY)
    assert result.outcome is not TransitionOutcome.COMMITTED and result.state_after == before
