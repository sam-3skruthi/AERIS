"""Deterministic grounding end-to-end: TurnSemantic -> UpdateRequest -> engine -> validator.

There is no parser yet, so each utterance's ``TurnSemantic`` is hand-written the
way an interpreter is expected to emit it (raw, open vocabulary). Everything
downstream is the real deterministic pipeline.
"""

from dataclasses import dataclass

import pytest

from missionstate.context import ContextResolver, RefKind, SessionContext
from missionstate.schema import (
    ConflictType,
    ConstraintStatus,
    Intent,
    MissionState,
    RawItem,
    RawMention,
    TaskAction,
    TaskRole,
    TaskStatus,
    TransitionOutcome,
    TransitionResult,
    TurnSemantic,
    UpdateOperation,
    ValidationOutcome,
)
from missionstate.state import apply
from missionstate.validation import RuleValidator

RESOLVER = ContextResolver()
VALIDATOR = RuleValidator()


@dataclass
class Dialogue:
    """Drives the three-step protocol and keeps the session."""

    session: SessionContext
    turn_no: int = 0
    last: TransitionResult | None = None

    def say(
        self, text: str, intent: Intent, op: UpdateOperation, *items: RawItem, **kw: object
    ) -> TransitionResult:
        self.turn_no += 1
        turn = TurnSemantic(
            turn_id=self.turn_no, text=text, intent=intent, operation=op, items=items, **kw
        )  # type: ignore[arg-type]
        resolution = RESOLVER.resolve(turn, self.session)
        result = apply(self.session.state, resolution.request, validator=VALIDATOR)
        self.session = resolution.session.observe(result, resolution.referenced)
        self.last = result
        return result

    @property
    def state(self) -> MissionState:
        return self.session.state

    def task(self, tid: str):
        return next(t for t in self.state.tasks if t.task_id == tid)


def M(text: str, hint: str | None = None) -> RawMention:  # noqa: N802
    """A plain mention: a *reference* to an existing entity (never creates, DEC-027)."""
    return RawMention(text=text, kind_hint=hint)


def D(text: str, hint: str | None = None) -> RawMention:  # noqa: N802
    """A mention the utterance explicitly introduces (a *declaration*)."""
    return RawMention(text=text, kind_hint=hint, declared=True)


def add(d: Dialogue, text: str, *items: RawItem) -> TransitionResult:
    return d.say(text, Intent.INSTRUCT, UpdateOperation.ADD, *items)


def mod(d: Dialogue, text: str, *items: RawItem) -> TransitionResult:
    return d.say(text, Intent.REVISE, UpdateOperation.MODIFY, *items)


@pytest.fixture
def d() -> Dialogue:
    return Dialogue(SessionContext.start("M-CTX"))


# --- required examples ---------------------------------------------------------------


def test_survey_zone_a_creates_entity_and_task(d: Dialogue) -> None:
    r = add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    assert r.outcome is TransitionOutcome.COMMITTED and r.request.operation is UpdateOperation.ADD
    assert [e.entity_id for e in d.state.spatial_entities] == ["Z-A"]
    assert (d.task("T-1").action, d.task("T-1").target) == (TaskAction.SURVEY, "Z-A")


def test_plain_mention_of_unknown_entity_is_unresolved_not_created(d: Dialogue) -> None:
    """DEC-027: 'the north tower' is a reference; with no such entity it is unresolved."""
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = add(
        d, "Also inspect the north tower.", RawItem(action="inspect", target=M("the north tower"))
    )
    assert r.outcome is TransitionOutcome.NOT_APPLIED
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION
    assert (
        r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT and r.conflicts[0].subject_ids == ()
    )
    assert [e.entity_id for e in d.state.spatial_entities] == ["Z-A"]


def test_declared_mention_creates_entity(d: Dialogue) -> None:
    """DEC-027: an explicitly introduced entity is created; later plain mentions resolve to it."""
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = add(
        d, "Also inspect the north tower.", RawItem(action="inspect", target=D("the north tower"))
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    tower = next(e for e in d.state.spatial_entities if e.entity_id == "S-NORTH")
    assert tower.name == "North Tower" and tower.kind == "structure"
    assert (d.task("T-2").action, d.task("T-2").target) == (TaskAction.INSPECT, "S-NORTH")
    r2 = mod(
        d,
        "Move it to the north tower.",
        RawItem(action="move", reference="it", target=M("north tower")),
    )
    # "it" = T-2, already targeting the tower: plain mention resolved (no creation), no change
    assert r2.outcome is TransitionOutcome.NO_CHANGE and d.session.bindings[-1][2] == "T-2"


def test_ambiguous_entity_mention_asks(d: Dialogue) -> None:
    add(
        d,
        "Add North Tower A and North Tower B.",
        RawItem(action="inspect", target=D("North Tower A")),
        RawItem(action="inspect", target=D("North Tower B")),
    )
    r = add(d, "Patrol the north tower.", RawItem(action="patrol", target=M("the north tower")))
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION
    assert r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT
    assert set(r.conflicts[0].subject_ids) == {"S-NORTH-A", "S-NORTH-B"}


def test_declaration_of_existing_name_resolves_instead_of_duplicating(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    add(d, "Patrol Zone A.", RawItem(action="patrol", target=D("zone a")))
    assert [e.entity_id for e in d.state.spatial_entities] == ["Z-A"]


def test_make_that_the_highest_priority_resolves_to_last_mentioned_task(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A"), priority="top priority"))
    add(d, "Also inspect the north tower.", RawItem(action="inspect", target=D("the north tower")))
    r = mod(
        d,
        "Make that the highest priority.",
        RawItem(action="make", reference="that", priority="the highest priority"),
    )
    assert (
        r.outcome is TransitionOutcome.COMMITTED and r.request.operation is UpdateOperation.MODIFY
    )
    assert d.task("T-2").priority == 1 and d.task("T-1").priority == 2  # explicit, literal re-rank
    assert d.session.bindings[-1] == (3, "that", "T-2")


def test_move_that_one_to_zone_b(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = mod(
        d,
        "Move that one to Zone B.",
        RawItem(action="move", reference="that one", target=D("Zone B")),
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    assert d.task("T-1").target == "Z-B" and "Z-B" in {
        e.entity_id for e in d.state.spatial_entities
    }


def test_keep_route_red_as_backup_creates_backup_traverse(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = add(
        d,
        "Keep Route Red as backup.",
        RawItem(action="keep", target=D("Route Red"), role="as backup"),
    )
    assert r.outcome is TransitionOutcome.COMMITTED and r.request.operation is UpdateOperation.ADD
    t2 = d.task("T-2")
    assert (t2.action, t2.target, t2.role) == (TaskAction.TRAVERSE, "R-RED", TaskRole.BACKUP)


def test_keep_zone_a_as_backup_modifies_existing_task(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A"), priority="top priority"))
    r = mod(
        d,
        "Keep Zone A active, but only as the backup.",
        RawItem(action="keep", target=M("Zone A"), role="backup"),
    )
    assert (
        r.outcome is TransitionOutcome.COMMITTED and r.request.operation is UpdateOperation.MODIFY
    )
    assert d.task("T-1").role is TaskRole.BACKUP and d.task("T-1").priority is None


def test_enter_zone_red_for_30_seconds(d: Dialogue) -> None:
    r = add(
        d,
        "Enter Zone Red for 30 seconds.",
        RawItem(action="enter", target=D("Zone Red"), temporal="for 30 seconds"),
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    assert d.task("T-1").action is TaskAction.TRAVERSE
    w = d.state.temporal_constraints[0]
    assert (w.subject_id, w.duration_s) == ("T-1", 30)


def test_do_not_enter_then_override_that_restriction(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    add(d, "Do not enter Zone Red.", RawItem(constraint="do not enter", target=D("Zone Red")))
    blocked = add(d, "Enter Zone Red.", RawItem(action="enter", target=D("Zone Red")))
    assert blocked.validation is ValidationOutcome.INVALID_REQUEST
    assert blocked.conflicts[0].type is ConflictType.CONSTRAINT_CONFLICT
    r = d.say(
        "Override that restriction.",
        Intent.REVISE,
        UpdateOperation.OVERRIDE,
        RawItem(action="override", reference="that restriction", precedence="override"),
    )
    assert (
        r.outcome is TransitionOutcome.COMMITTED and r.request.operation is UpdateOperation.OVERRIDE
    )
    assert d.state.constraints[0].status is ConstraintStatus.OVERRIDDEN
    assert (
        add(d, "Enter Zone Red.", RawItem(action="enter", target=D("Zone Red"))).outcome
        is TransitionOutcome.COMMITTED
    )


def test_override_with_superseding_instruction_in_one_turn(d: Dialogue) -> None:
    add(d, "Do not enter Zone Red.", RawItem(constraint="do not enter", target=D("Zone Red")))
    r = d.say(
        "Override that restriction; enter Zone Red for 30 seconds only.",
        Intent.REVISE,
        UpdateOperation.OVERRIDE,
        RawItem(reference="that restriction", precedence="override"),
        RawItem(action="enter", target=D("Zone Red"), temporal="30 seconds only"),
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    assert d.state.constraints[0].status is ConstraintStatus.OVERRIDDEN
    assert d.state.temporal_constraints[0].duration_s == 30 and d.task("T-1").target == "Z-RED"


def test_do_that_again_is_a_documented_limitation(d: Dialogue) -> None:
    """DEC-029: repetition semantics are undefined; the resolver asks instead of inventing them."""
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = add(d, "Do that again.", RawItem(action="do that again"))
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION and r.conflicts == ()
    assert d.state.state_version == 1


def test_keep_the_previous_plan_is_no_op(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = d.say("Keep the previous plan.", Intent.ACKNOWLEDGE, UpdateOperation.NO_OP)
    assert r.outcome is TransitionOutcome.NO_CHANGE and d.state.state_version == 1


def test_cancel_by_description_and_by_pronoun(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    add(d, "Also inspect the north tower.", RawItem(action="inspect", target=D("the north tower")))
    r = d.say(
        "Cancel the north tower inspection.",
        Intent.CANCEL,
        UpdateOperation.REMOVE,
        RawItem(action="cancel", reference="the north tower inspection"),
    )
    assert r.outcome is TransitionOutcome.COMMITTED and d.task("T-2").status is TaskStatus.CANCELLED
    r2 = d.say(
        "Drop it.", Intent.CANCEL, UpdateOperation.REMOVE, RawItem(action="drop", reference="it")
    )
    assert (
        r2.outcome is TransitionOutcome.COMMITTED and d.task("T-1").status is TaskStatus.CANCELLED
    )


def test_unsupported_concept_is_explicit(d: Dialogue) -> None:
    r = add(
        d,
        "Deploy the ground robots to Zone A.",
        RawItem(action="deploy ground robots", target=M("Zone A")),
    )
    assert r.validation is ValidationOutcome.UNSUPPORTED_REQUEST
    assert r.request.unsupported_concepts == ("deploy ground robots",)
    assert r.state_after.state_version == 0


def test_unsupported_temporal_and_priority_phrases(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = mod(d, "Do it whenever.", RawItem(reference="it", temporal="whenever"))
    assert (
        r.validation is ValidationOutcome.UNSUPPORTED_REQUEST
        and r.request.unsupported_concepts == ("whenever",)
    )
    r2 = mod(
        d,
        "Make it kind of important.",
        RawItem(action="make", reference="it", priority="kind of important"),
    )
    assert r2.validation is ValidationOutcome.UNSUPPORTED_REQUEST


# --- references: aliases, pronouns, demonstratives, multiple candidates ------------------


def test_alias_reference(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and keep Route Red as backup.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="keep", target=D("Route Red"), role="backup"),
    )
    # give the route an alias via the registry: the mission's entity registry is the state's
    assert d.task("T-2").target == "R-RED"
    r = d.say(
        "Drop the red route.",
        Intent.CANCEL,
        UpdateOperation.REMOVE,
        RawItem(action="drop", reference="the red route"),
    )
    assert r.outcome is TransitionOutcome.COMMITTED and d.task("T-2").status is TaskStatus.CANCELLED


def test_pronoun_with_single_active_task_is_unique(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = mod(d, "Make it top priority.", RawItem(action="make", reference="it", priority="top"))
    assert r.outcome is TransitionOutcome.COMMITTED and d.task("T-1").priority == 1


def test_pronoun_prefers_most_recent_salient_task(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    add(d, "Also patrol Zone B.", RawItem(action="patrol", target=D("Zone B")))
    r = mod(d, "Move it to Zone C.", RawItem(action="move", reference="it", target=D("Zone C")))
    assert r.outcome is TransitionOutcome.COMMITTED and d.task("T-2").target == "Z-C"


def test_the_other_one_excludes_last_referenced(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and patrol Zone B.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="patrol", target=D("Zone B")),
    )
    mod(
        d,
        "Make the patrol top priority.",
        RawItem(action="make", reference="the patrol", priority="top"),
    )
    r = mod(
        d,
        "Make the other one secondary.",
        RawItem(action="make", reference="the other one", priority="secondary"),
    )
    assert r.outcome is TransitionOutcome.COMMITTED
    assert d.task("T-1").priority == 2 and d.task("T-2").priority == 1


def test_previous_and_first_and_explicit_id(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    add(d, "Patrol Zone B.", RawItem(action="patrol", target=D("Zone B")))
    add(d, "Inspect Zone C.", RawItem(action="inspect", target=D("Zone C")))
    r = mod(
        d,
        "Move the previous one to Zone D.",
        RawItem(action="move", reference="the previous one", target=D("Zone D")),
    )
    assert r.outcome is TransitionOutcome.COMMITTED and d.task("T-2").target == "Z-D"
    r2 = mod(
        d,
        "Move the first one to Zone E.",
        RawItem(action="move", reference="the first one", target=D("Zone E")),
    )
    assert d.task("T-1").target == "Z-E" and r2.outcome is TransitionOutcome.COMMITTED
    r3 = mod(d, "Move T-3 to Zone F.", RawItem(action="move", reference="T-3", target=D("Zone F")))
    assert d.task("T-3").target == "Z-F" and r3.outcome is TransitionOutcome.COMMITTED


def test_multiple_candidates_are_never_guessed(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and patrol Zone B.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="patrol", target=D("Zone B")),
    )
    r = mod(
        d,
        "Move that one to Zone C.",
        RawItem(action="move", reference="that one", target=D("Zone C")),
    )
    assert r.outcome is TransitionOutcome.NOT_APPLIED
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION
    assert r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT
    assert set(r.conflicts[0].subject_ids) == {"T-1", "T-2"}
    assert "Zone A" in (r.clarification or "") and "Zone B" in (r.clarification or "")
    assert d.state.state_version == 1 and d.session.pending is not None


def test_unresolved_reference_asks_without_candidates(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    r = d.say(
        "Cancel the bridge inspection.",
        Intent.CANCEL,
        UpdateOperation.REMOVE,
        RawItem(action="cancel", reference="the bridge inspection"),
    )
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION
    assert (
        r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT and r.conflicts[0].subject_ids == ()
    )


# --- clarification continuation ----------------------------------------------------------


def test_clarification_answer_completes_the_original_instruction(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and patrol Zone B.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="patrol", target=D("Zone B")),
    )
    asked = mod(
        d,
        "Move that one to Zone C.",
        RawItem(action="move", reference="that one", target=D("Zone C")),
    )
    assert asked.validation is ValidationOutcome.NEEDS_CLARIFICATION
    answer = d.say(
        "The patrol.",
        Intent.ANSWER_CLARIFICATION,
        UpdateOperation.MODIFY,
        RawItem(reference="the patrol"),
    )
    assert (
        answer.outcome is TransitionOutcome.COMMITTED
        and answer.request.operation is UpdateOperation.MODIFY
    )
    assert d.task("T-2").target == "Z-C" and d.task("T-1").target == "Z-A"
    assert d.session.pending is None


def test_clarification_answer_by_zone_name_then_salience_follows(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and patrol Zone B.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="patrol", target=D("Zone B")),
    )
    mod(
        d,
        "Make that one top priority.",
        RawItem(action="make", reference="that one", priority="top"),
    )
    r = d.say(
        "Zone A.", Intent.ANSWER_CLARIFICATION, UpdateOperation.MODIFY, RawItem(reference="Zone A")
    )
    assert r.outcome is TransitionOutcome.COMMITTED and d.task("T-1").priority == 1
    # the answered task is now the unique salient antecedent: no new clarification
    r2 = mod(
        d,
        "Move that one to Zone D.",
        RawItem(action="move", reference="that one", target=D("Zone D")),
    )
    assert r2.outcome is TransitionOutcome.COMMITTED and d.task("T-1").target == "Z-D"


def test_clarification_answer_by_explicit_id(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and patrol Zone B.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="patrol", target=D("Zone B")),
    )
    mod(
        d,
        "Move that one to Zone D.",
        RawItem(action="move", reference="that one", target=D("Zone D")),
    )
    r = d.say("T-2.", Intent.ANSWER_CLARIFICATION, UpdateOperation.MODIFY, RawItem(reference="T-2"))
    assert r.outcome is TransitionOutcome.COMMITTED and d.task("T-2").target == "Z-D"
    assert d.task("T-1").target == "Z-A"


def test_ambiguous_answer_asks_again(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and patrol Zone B.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="patrol", target=D("Zone B")),
    )
    mod(
        d,
        "Move that one to Zone C.",
        RawItem(action="move", reference="that one", target=D("Zone C")),
    )
    r = d.say(
        "That one.",
        Intent.ANSWER_CLARIFICATION,
        UpdateOperation.MODIFY,
        RawItem(reference="that one"),
    )
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION and d.session.pending is not None


def test_operator_moving_on_clears_pending(d: Dialogue) -> None:
    add(
        d,
        "Survey Zone A and patrol Zone B.",
        RawItem(action="survey", target=D("Zone A")),
        RawItem(action="patrol", target=D("Zone B")),
    )
    mod(
        d,
        "Move that one to Zone C.",
        RawItem(action="move", reference="that one", target=D("Zone C")),
    )
    r = add(
        d, "Also inspect the north tower.", RawItem(action="inspect", target=D("the north tower"))
    )
    assert r.outcome is TransitionOutcome.COMMITTED and d.session.pending is None


# --- determinism ---------------------------------------------------------------------------


def test_repeated_resolution_is_deterministic() -> None:
    def run() -> list[str]:
        d = Dialogue(SessionContext.start("M-DET"))
        out: list[str] = []
        add(
            d,
            "Survey Zone A and patrol Zone B.",
            RawItem(action="survey", target=D("Zone A")),
            RawItem(action="patrol", target=D("Zone B")),
        )
        mod(
            d,
            "Make the patrol top priority.",
            RawItem(action="make", reference="the patrol", priority="top"),
        )
        mod(
            d,
            "Move the other one to Zone C.",
            RawItem(action="move", reference="the other one", target=D("Zone C")),
        )
        mod(
            d,
            "Move that one to Zone D.",
            RawItem(action="move", reference="that one", target=D("Zone D")),
        )
        d.say(
            "The patrol.",
            Intent.ANSWER_CLARIFICATION,
            UpdateOperation.MODIFY,
            RawItem(reference="the patrol"),
        )
        add(d, "Do not enter Zone Red.", RawItem(constraint="do not enter", target=D("Zone Red")))
        out.append(d.state.model_dump_json())
        out.extend(f"{b}" for b in d.session.bindings)
        return out

    assert run() == run()


def test_resolver_never_mutates_session_or_state(d: Dialogue) -> None:
    add(d, "Survey Zone A.", RawItem(action="survey", target=D("Zone A")))
    before_state = d.state.model_dump_json()
    before_session = d.session
    turn = TurnSemantic(
        turn_id=9,
        text="Move it to Zone B.",
        intent=Intent.REVISE,
        operation=UpdateOperation.MODIFY,
        items=(RawItem(action="move", reference="it", target=D("Zone B")),),
    )
    RESOLVER.resolve(turn, d.session)
    assert d.state.model_dump_json() == before_state and d.session == before_session
    assert d.session.pending is None and RefKind.TASK  # session untouched
