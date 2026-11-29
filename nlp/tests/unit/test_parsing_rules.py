"""The rule-based interpreter's documented grammar (surface segmentation only)."""

import pytest

from missionstate.parsing import RuleBasedInterpreter, UnparseableUtteranceError
from missionstate.schema import Intent, InterpretationContext, KnownEntity, UpdateOperation

R = RuleBasedInterpreter()
EMPTY = InterpretationContext.empty()
KNOWN = InterpretationContext(
    known_entities=(
        KnownEntity(name="Zone A", kind="zone"),
        KnownEntity(name="Route Red", kind="route", aliases=("red corridor",)),
        KnownEntity(name="North Tower", kind="structure"),
    )
)


def parse(text: str, ctx: InterpretationContext = EMPTY, turn_id: int = 1):
    return R.interpret(text, turn_id, ctx)


def test_task_with_bare_proper_name_is_declared_when_unknown() -> None:
    t = parse("Survey Zone A.")
    assert (t.intent, t.operation) == (Intent.INSTRUCT, UpdateOperation.ADD)
    item = t.items[0]
    assert item.action == "survey" and item.target is not None
    assert item.target.text == "Zone A" and item.target.kind_hint == "zone" and item.target.declared


def test_known_proper_name_is_a_reference() -> None:
    t = parse("Patrol Zone A.", KNOWN)
    assert t.items[0].target is not None and not t.items[0].target.declared


def test_definite_description_is_never_declared() -> None:
    t = parse("Also inspect the north tower.")
    assert t.items[0].action == "inspect"
    assert t.items[0].target is not None
    assert t.items[0].target.text == "the north tower" and not t.items[0].target.declared
    assert t.items[0].target.kind_hint == "structure"


def test_explicit_declaration() -> None:
    t = parse("Add a new waypoint called Alpha.")
    item = t.items[0]
    assert item.target is not None and item.target.declared and item.target.kind_hint == "waypoint"
    assert item.extra == {"declaration": True} and t.operation is UpdateOperation.ADD


def test_priority_and_reference() -> None:
    t = parse("Make that the highest priority.")
    assert t.operation is UpdateOperation.MODIFY and t.intent is Intent.REVISE
    assert t.items[0].reference == "that" and t.items[0].priority == "the highest priority"
    t2 = parse("Prioritize Zone C.")
    assert t2.items[0].action == "prioritize" and t2.items[0].target is not None


def test_move_reference_to_target() -> None:
    t = parse("Move that one to Zone B.")
    assert t.items[0].action == "move" and t.items[0].reference == "that one"
    assert t.items[0].target is not None and t.items[0].target.text == "Zone B"


def test_keep_as_backup_and_keep_active_only_as_backup() -> None:
    t = parse("Keep Route Red as backup.")
    assert t.items[0].action == "keep" and t.items[0].role == "backup"
    assert t.items[0].target is not None and t.items[0].target.declared
    t2 = parse("Keep Zone A active, but only as the backup.", KNOWN)
    assert t2.items[0].role == "backup" and t2.items[0].target is not None
    assert t2.items[0].target.text == "Zone A" and t2.operation is UpdateOperation.MODIFY


def test_temporal_expressions() -> None:
    t = parse("Enter Zone Red for 30 seconds.")
    assert t.items[0].action == "enter" and t.items[0].temporal == "for 30 seconds"
    t2 = parse("Survey Zone A from 10:00 to 11:00.")
    assert t2.items[0].temporal == "from 10:00 to 11:00"
    t3 = parse("Patrol Zone B at 09:30 for 10 minutes.")
    assert t3.items[0].temporal == "at 09:30 for 10 minutes"


def test_negated_constraint_and_override() -> None:
    t = parse("Do not enter Zone Red.")
    assert t.items[0].constraint == "do not enter" and t.items[0].negated
    assert t.items[0].target is not None and t.items[0].target.text == "Zone Red"
    t2 = parse("Override that restriction.")
    assert t2.operation is UpdateOperation.OVERRIDE
    assert t2.items[0].reference == "that restriction" and t2.items[0].precedence == "override"


def test_compound_instructions() -> None:
    t = parse("Survey Zone A and keep Route Red as backup.")
    assert [i.action for i in t.items] == ["survey", "keep"]
    assert t.operation is UpdateOperation.ADD
    t2 = parse("Override that restriction; enter Zone Red for 30 seconds only.")
    assert t2.operation is UpdateOperation.OVERRIDE and len(t2.items) == 2
    assert t2.items[1].temporal == "for 30 seconds only"
    t3 = parse("Cancel the patrol and inspect the north tower.")
    assert t3.items[0].action == "cancel" and t3.items[0].reference == "the patrol"


def test_and_inside_a_target_is_not_a_split() -> None:
    t = parse("Survey Zone A and Zone B.")  # not two verbs -> one item, compound target text
    assert len(t.items) == 1


def test_cancel_by_description_and_pronoun() -> None:
    t = parse("Cancel the north tower inspection.")
    assert (t.operation, t.intent) == (UpdateOperation.REMOVE, Intent.CANCEL)
    assert t.items[0].reference == "the north tower inspection"
    assert parse("Drop it.").items[0].reference == "it"


def test_no_op_and_again() -> None:
    t = parse("Okay, keep the previous plan.")
    assert t.operation is UpdateOperation.NO_OP and t.intent is Intent.ACKNOWLEDGE and not t.items
    t2 = parse("Do that again.")
    assert t2.items[0].action == "do that again"


def test_answer_to_pending_question_is_labelled() -> None:
    ctx = InterpretationContext(pending_question="Which task?")
    t = parse("The patrol.", ctx)
    assert t.intent is Intent.ANSWER_CLARIFICATION and t.items[0].reference == "The patrol"
    t2 = parse("Move T-2 to Zone D.", ctx)
    assert t2.intent is Intent.REVISE  # a full instruction is not an answer
    with pytest.raises(UnparseableUtteranceError):
        parse("The patrol.")  # without a pending question a bare phrase is unparseable


def test_unknown_verb_with_recognisable_target_has_low_confidence() -> None:
    t = parse("Deploy the ground robots to Zone A.")
    assert t.confidence == 0.6 and t.items[0].action == "deploy the ground robots to"


@pytest.mark.parametrize("text", ["", "   ", "banana", "please"])
def test_unparseable_raises(text: str) -> None:
    with pytest.raises(UnparseableUtteranceError):
        parse(text)


def test_repeated_calls_are_deterministic() -> None:
    text = "Override that restriction; enter Zone Red for 30 seconds only."
    assert parse(text, KNOWN, 4) == parse(text, KNOWN, 4)
