"""Text -> RuleBasedInterpreter -> ContextResolver -> engine -> validator, end to end.

Also demonstrates provider replacement: the same dialogue driven by a scripted
structured-output provider yields the same states. Parser failures are
contained: a ``ParserError`` leaves session and state untouched.
"""

import json
from dataclasses import dataclass

import pytest

from missionstate.context import ContextResolver, SessionContext
from missionstate.parsing import (
    ParserError,
    RuleBasedInterpreter,
    ScriptedProvider,
    SemanticInterpreter,
    StructuredOutputInterpreter,
)
from missionstate.schema import (
    ConflictType,
    ConstraintStatus,
    MissionState,
    TaskAction,
    TaskRole,
    TaskStatus,
    TransitionOutcome,
    TransitionResult,
    ValidationOutcome,
)
from missionstate.state import apply
from missionstate.validation import RuleValidator

RESOLVER = ContextResolver()
VALIDATOR = RuleValidator()


@dataclass
class Session:
    interpreter: SemanticInterpreter
    session: SessionContext
    turn_no: int = 0

    def say(self, text: str) -> TransitionResult:
        self.turn_no += 1
        turn = self.interpreter.interpret(text, self.turn_no, self.session.interpretation_context())
        resolution = RESOLVER.resolve(turn, self.session)
        result = apply(self.session.state, resolution.request, validator=VALIDATOR)
        self.session = resolution.session.observe(result, resolution.referenced, utterance=text)
        return result

    @property
    def state(self) -> MissionState:
        return self.session.state

    def task(self, tid: str):
        return next(t for t in self.state.tasks if t.task_id == tid)


@pytest.fixture
def s() -> Session:
    return Session(RuleBasedInterpreter(), SessionContext.start("M-TXT"))


def test_required_utterances_end_to_end(s: Session) -> None:
    assert s.say("Survey Zone A.").outcome is TransitionOutcome.COMMITTED
    assert s.say("Keep Route Red as backup.").outcome is TransitionOutcome.COMMITTED
    assert (s.task("T-2").action, s.task("T-2").role) == (TaskAction.TRAVERSE, TaskRole.BACKUP)

    r = s.say("Also inspect the north tower.")  # a reference to nothing: never created
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION
    assert r.conflicts[0].type is ConflictType.REFERENCE_CONFLICT

    assert s.say("Add a new tower called North Tower.").outcome is TransitionOutcome.COMMITTED
    assert s.say("Also inspect the north tower.").outcome is TransitionOutcome.COMMITTED
    assert s.task("T-3").target == "S-NORTH"

    assert s.say("Make that the highest priority.").outcome is TransitionOutcome.COMMITTED
    assert s.task("T-3").priority == 1

    r = s.say("Move that one to Zone B.")
    assert r.outcome is TransitionOutcome.COMMITTED and s.task("T-3").target == "Z-B"

    assert s.say("Do not enter Zone Red.").outcome is TransitionOutcome.COMMITTED
    blocked = s.say("Enter Zone Red for 30 seconds.")
    assert blocked.validation is ValidationOutcome.INVALID_REQUEST
    assert s.say("Override that restriction.").outcome is TransitionOutcome.COMMITTED
    assert s.state.constraints[0].status is ConstraintStatus.OVERRIDDEN
    r = s.say("Enter Zone Red for 30 seconds.")
    assert r.outcome is TransitionOutcome.COMMITTED
    assert s.state.temporal_constraints[0].duration_s == 30

    again = s.say("Do that again.")
    assert again.validation is ValidationOutcome.NEEDS_CLARIFICATION  # DEC-029 limitation

    r = s.say("Okay, keep the previous plan.")
    assert r.outcome is TransitionOutcome.NO_CHANGE

    r = s.say("Cancel the north tower inspection.")  # T-3 was moved to Zone B: no such task now
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION
    r = s.say("Cancel the inspection.")
    assert r.outcome is TransitionOutcome.COMMITTED and s.task("T-3").status is TaskStatus.CANCELLED


def test_prioritize_unknown_target_asks_instead_of_inferring(s: Session) -> None:
    s.say("Survey Zone A.")
    r = s.say("Prioritize Zone C.")  # declared (bare proper name) but no task/action stated
    assert r.validation is ValidationOutcome.NEEDS_CLARIFICATION and r.conflicts == ()
    assert "Zone C" in (r.clarification or "")


def test_unsupported_concept_flows_through_as_unsupported(s: Session) -> None:
    r = s.say("Deploy the ground robots to Zone A.")
    assert r.validation is ValidationOutcome.UNSUPPORTED_REQUEST
    assert r.request.unsupported_concepts == ("deploy the ground robots to",)


def test_parser_error_is_contained(s: Session) -> None:
    s.say("Survey Zone A.")
    before = (s.state, s.session)
    with pytest.raises(ParserError):
        s.say("banana")
    assert s.state is before[0] and s.session == before[1]


def test_clarification_continuation_from_text(s: Session) -> None:
    s.say("Survey Zone A and patrol Zone B.")
    asked = s.say("Move that one to Zone C.")
    assert asked.validation is ValidationOutcome.NEEDS_CLARIFICATION
    r = s.say("The patrol.")  # bare answer completes the pending instruction
    assert r.outcome is TransitionOutcome.COMMITTED and s.task("T-2").target == "Z-C"
    assert s.task("T-1").target == "Z-A"


def _scripted_outputs() -> list[str]:
    return [
        json.dumps(
            {
                "intent": "instruct",
                "operation": "ADD",
                "items": [
                    {
                        "action": "survey",
                        "target": {"text": "Zone A", "kind_hint": "zone", "declared": True},
                    }
                ],
            }
        ),
        "{malformed",  # first attempt of turn 2 is malformed -> retried
        json.dumps(
            {
                "intent": "revise",
                "operation": "MODIFY",
                "items": [{"action": "make", "reference": "it", "priority": "top priority"}],
                "confidence": 0.8,
            }
        ),
    ]


def test_provider_replacement_yields_same_states() -> None:
    rules = Session(RuleBasedInterpreter(), SessionContext.start("M-A"))
    rules.say("Survey Zone A.")
    rules.say("Make it top priority.")

    provider = ScriptedProvider(_scripted_outputs())
    llm = Session(StructuredOutputInterpreter(provider), SessionContext.start("M-A"))
    llm.say("Survey Zone A.")
    llm.say("Make it top priority.")

    assert rules.state == llm.state
    assert rules.task("T-1").priority == 1
    assert len(provider.prompts) == 3  # 1 + (1 failed + 1 retry)
    assert "Zone A (zone)" in provider.prompts[1].user  # context reached the provider


def test_text_pipeline_is_deterministic() -> None:
    def run() -> str:
        s = Session(RuleBasedInterpreter(), SessionContext.start("M-D"))
        for text in (
            "Survey Zone A and keep Route Red as backup.",
            "Do not enter Zone Red.",
            "Enter Zone Red.",
            "Override that restriction; enter Zone Red for 30 seconds only.",
            "Make it the highest priority.",
            "Cancel the survey.",
        ):
            s.say(text)
        return s.state.model_dump_json()

    assert run() == run()
