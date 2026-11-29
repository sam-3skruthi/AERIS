"""Structured-output validation and retry at the provider boundary."""

import json

import pytest

from missionstate.parsing import (
    DeterministicMockInterpreter,
    MalformedOutputError,
    ParserError,
    SchemaViolationError,
    ScriptedProvider,
    SemanticInterpreter,
    StructuredOutputInterpreter,
    UnparseableUtteranceError,
    parse_turn_semantic,
)
from missionstate.schema import (
    Intent,
    InterpretationContext,
    KnownEntity,
    RawItem,
    RawMention,
    TurnSemantic,
    UpdateOperation,
)

CTX = InterpretationContext.empty()
GOOD = {
    "intent": "instruct",
    "operation": "ADD",
    "items": [
        {"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": True}}
    ],
    "confidence": 0.9,
}


def good_json(**over: object) -> str:
    return json.dumps({**GOOD, **over})


# --- validation ---------------------------------------------------------------------------


def test_valid_output_is_parsed_and_stamped() -> None:
    t = parse_turn_semantic(good_json(), turn_id=3, text="Survey Zone A.")
    assert t.turn_id == 3 and t.text == "Survey Zone A." and t.confidence == 0.9
    assert t.items[0].target is not None and t.items[0].target.declared


def test_code_fences_are_tolerated() -> None:
    raw = "```json\n" + good_json() + "\n```"
    assert parse_turn_semantic(raw, turn_id=1, text="x").operation is UpdateOperation.ADD


@pytest.mark.parametrize("raw", ["not json", "{", "[1, 2]", "", "null"])
def test_malformed_output(raw: str) -> None:
    with pytest.raises(MalformedOutputError) as e:
        parse_turn_semantic(raw, turn_id=1, text="x")
    assert e.value.raw_output == raw


@pytest.mark.parametrize(
    ("over", "fragment"),
    [
        ({"intent": None}, "intent"),  # missing required field
        ({"operation": None}, "operation"),
        ({"operation": "UPSERT"}, "operation"),  # unknown enum
        ({"intent": "greet"}, "intent"),
        ({"confidence": 1.5}, "confidence"),
        ({"confidence": -0.1}, "confidence"),
        ({"items": []}, "at least one semantic item"),
        ({"operation": "NO_OP"}, "must not carry semantic items"),
        ({"bogus": 1}, "bogus"),  # extra field
        ({"items": [{}]}, "expresses nothing"),
        ({"turn_id": 99}, "turn_id does not match"),
    ],
)
def test_schema_violations(over: dict[str, object], fragment: str) -> None:
    payload = {**GOOD, **over}
    payload = {k: v for k, v in payload.items() if v is not None}
    with pytest.raises(SchemaViolationError, match=fragment):
        parse_turn_semantic(json.dumps(payload), turn_id=1, text="x")


def test_unknown_raw_vocabulary_is_accepted_by_the_parser() -> None:
    """Raw fields are open (DEC-011): 'deploy ground robots' is a valid *interpretation*."""
    t = parse_turn_semantic(
        good_json(items=[{"action": "deploy ground robots", "target": {"text": "Zone A"}}]),
        turn_id=1,
        text="x",
    )
    assert t.items[0].action == "deploy ground robots"


def test_multiple_items_negation_temporal_and_references() -> None:
    t = parse_turn_semantic(
        good_json(
            operation="OVERRIDE",
            intent="revise",
            items=[
                {"reference": "that restriction", "precedence": "override"},
                {"action": "enter", "target": {"text": "Zone Red"}, "temporal": "for 30 seconds"},
                {"reference": "the patrol", "negated": True},
            ],
        ),
        turn_id=1,
        text="x",
    )
    assert len(t.items) == 3
    assert t.items[0].precedence == "override" and t.items[1].temporal == "for 30 seconds"
    assert t.items[2].negated and t.items[2].reference == "the patrol"


# --- retry at the adapter boundary --------------------------------------------------------


def test_retry_once_recovers_from_malformed_first_output() -> None:
    provider = ScriptedProvider(["{oops", good_json()])
    interp = StructuredOutputInterpreter(provider)
    t = interp.interpret("Survey Zone A.", 1, CTX)
    assert t.operation is UpdateOperation.ADD
    assert len(provider.prompts) == 2
    assert provider.prompts[0].repair_feedback is None
    assert "rejected" in (provider.prompts[1].repair_feedback or "")
    assert provider.prompts[1].json_schema["title"] == "TurnSemantic"


def test_two_bad_outputs_fail_safely_with_attempt_count() -> None:
    provider = ScriptedProvider(["{oops", json.dumps({**GOOD, "confidence": 7})])
    with pytest.raises(SchemaViolationError) as e:
        StructuredOutputInterpreter(provider).interpret("Survey Zone A.", 1, CTX)
    assert e.value.attempts == 2 and e.value.raw_output is not None
    assert len(provider.prompts) == 2  # exactly one retry


def test_good_first_output_does_not_retry() -> None:
    provider = ScriptedProvider([good_json(), "{never used"])
    StructuredOutputInterpreter(provider).interpret("Survey Zone A.", 1, CTX)
    assert len(provider.prompts) == 1


def test_prompt_carries_context_not_state() -> None:
    ctx = InterpretationContext(
        known_entities=(KnownEntity(name="Zone A", kind="zone", aliases=("alpha",)),),
        recent_utterances=("Survey Zone A.",),
        pending_question="Which one?",
    )
    provider = ScriptedProvider([good_json()])
    StructuredOutputInterpreter(provider).interpret("Patrol it.", 2, ctx)
    user = provider.prompts[0].user
    assert "Zone A (zone) aka alpha" in user and "Survey Zone A." in user and "Which one?" in user
    assert "T-1" not in user and "state_version" not in user


# --- provider replacement / interchangeable interpreters -------------------------------------


def _script() -> dict[str, TurnSemantic]:
    return {
        "Survey Zone A.": TurnSemantic(
            turn_id=1,
            text="Survey Zone A.",
            intent=Intent.INSTRUCT,
            operation=UpdateOperation.ADD,
            items=(RawItem(action="survey", target=RawMention(text="Zone A", declared=True)),),
        )
    }


def test_interpreters_are_interchangeable() -> None:
    mock: SemanticInterpreter = DeterministicMockInterpreter(_script())
    structured: SemanticInterpreter = StructuredOutputInterpreter(ScriptedProvider([good_json()]))
    a = mock.interpret("survey zone a", 5, CTX)
    b = structured.interpret("Survey Zone A.", 5, CTX)
    assert a.turn_id == b.turn_id == 5
    assert a.items[0].action == b.items[0].action == "survey"
    assert mock.name == "mock" and structured.name == "structured[scripted]"


def test_mock_is_deterministic_and_fails_safely() -> None:
    mock = DeterministicMockInterpreter(_script())
    assert mock.interpret("Survey Zone A.", 1, CTX) == mock.interpret("Survey Zone A.", 1, CTX)
    with pytest.raises(UnparseableUtteranceError):
        mock.interpret("Deploy the robots.", 1, CTX)
    assert issubclass(UnparseableUtteranceError, ParserError)
