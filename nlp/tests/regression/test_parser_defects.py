"""Regression tests for the defects found by the 2026-11-23 audit (rule interpreter)."""

import pytest

from missionstate.orchestration import MissionOrchestrator, TurnStatus
from missionstate.parsing import RuleBasedInterpreter
from missionstate.schema import ResourceKind, TaskAction


@pytest.fixture
def run():  # type: ignore[no-untyped-def]
    o = MissionOrchestrator(RuleBasedInterpreter())
    sid = o.create_session().session_id
    return lambda text: o.submit(sid, text), lambda: o.state(sid)


def test_use_uav_to_survey_does_not_invent_an_entity(run) -> None:  # type: ignore[no-untyped-def]
    say, state = run
    r = say("Use UAV-1 to survey Zone A.")
    assert r.status is TurnStatus.COMMITTED
    s = state()
    assert [e.entity_id for e in s.spatial_entities] == ["Z-A"]
    assert (s.tasks[0].action, s.tasks[0].target) == (TaskAction.SURVEY, "Z-A")
    assert s.resources[0].kind is ResourceKind.UAV
    assert s.resources[0].assigned_task_ids == (s.tasks[0].task_id,)


def test_assignment_is_never_dropped(run) -> None:  # type: ignore[no-untyped-def]
    say, state = run
    assert say("Assign UAV-1 to survey Sector Alpha.").status is TurnStatus.COMMITTED
    s = state()
    assert len(s.resources) == 1 and s.resources[0].name == "UAV-1"
    assert s.resources[0].assigned_task_ids == ("T-1",)


def test_assign_to_existing_task_by_reference(run) -> None:  # type: ignore[no-untyped-def]
    say, state = run
    say("Survey Zone A.")
    assert say("Assign UAV-2 to that.").status is TurnStatus.COMMITTED
    assert state().resources[0].assigned_task_ids == ("T-1",)


def test_after_clause_creates_dependency_not_a_bogus_zone(run) -> None:  # type: ignore[no-untyped-def]
    say, state = run
    say("Survey Zone A.")
    assert say("Patrol Zone B after the survey.").status is TurnStatus.COMMITTED
    s = state()
    assert {e.entity_id for e in s.spatial_entities} == {"Z-A", "Z-B"}
    d = s.dependencies[0]
    assert (d.predecessor_task_id, d.successor_task_id) == ("T-1", "T-2")


def test_before_clause_direction(run) -> None:  # type: ignore[no-untyped-def]
    say, state = run
    say("Survey Zone A.")
    say("Patrol Zone B before the survey.")
    d = state().dependencies[0]
    assert (d.predecessor_task_id, d.successor_task_id) == ("T-2", "T-1")


@pytest.mark.parametrize("phrase", ["that task", "this task"])
def test_that_task_and_this_task_are_references(run, phrase: str) -> None:  # type: ignore[no-untyped-def]
    say, state = run
    say("Survey Zone A.")
    r = say(f"Make {phrase} the highest priority.")
    assert r.status is TurnStatus.COMMITTED and state().tasks[0].priority == 1


def test_remove_that_task_resolves_unique_task(run) -> None:  # type: ignore[no-untyped-def]
    say, _state = run
    say("Survey Zone A.")
    assert say("Remove that task.").status is TurnStatus.COMMITTED


def test_clarification_wording_is_not_the_entity_jargon(run) -> None:  # type: ignore[no-untyped-def]
    say, _ = run
    r = say("Move that one to Zone B.")
    assert r.status is TurnStatus.NEEDS_CLARIFICATION
    assert "a entity" not in r.message and "entity" not in r.message


def test_unsafe_phrases_fail_loudly_never_commit_malformed_state(run) -> None:  # type: ignore[no-untyped-def]
    say, state = run
    for text in ("Survey Zone A with UAV-1 then", "Fly UAV-1 to after Zone B", "banana"):
        assert say(text).status is not TurnStatus.COMMITTED
    assert state().state_version == 0 and not state().spatial_entities


def test_targetless_spatial_restriction_is_never_committed() -> None:
    """Found with a real LLM (qwen3:4b): 'Do not enter Zone Red.' came back without a target."""
    import json

    from missionstate.parsing import ScriptedProvider, StructuredOutputInterpreter

    out = json.dumps(
        {
            "intent": "instruct",
            "operation": "ADD",
            "items": [
                {
                    "action": "do not enter",
                    "constraint": "do not enter",
                    "negated": True,
                    "extra": {"kind": "constraint"},
                }
            ],
        }
    )
    o = MissionOrchestrator(StructuredOutputInterpreter(ScriptedProvider([out])))
    sid = o.create_session().session_id
    r = o.submit(sid, "Do not enter Zone Red.")
    assert r.status is TurnStatus.NEEDS_CLARIFICATION and o.state(sid).state_version == 0
    assert "Which place" in r.message


def test_out_of_ontology_resource_kind_is_unsupported_not_a_crash() -> None:
    """Found with qwen3:4b: extra.kind='monitoring' raised an uncaught ValueError."""
    import json

    from missionstate.parsing import ScriptedProvider, StructuredOutputInterpreter

    out = json.dumps(
        {
            "intent": "instruct",
            "operation": "ADD",
            "items": [
                {
                    "action": "survey",
                    "target": {"text": "Zone A", "kind_hint": "zone", "declared": True},
                    "resource": "UAV-9",
                    "extra": {"kind": "monitoring"},
                }
            ],
        }
    )
    o = MissionOrchestrator(StructuredOutputInterpreter(ScriptedProvider([out])))
    sid = o.create_session().session_id
    r = o.submit(sid, "Survey Zone A with UAV-9.")
    assert r.status is TurnStatus.UNSUPPORTED and o.state(sid).state_version == 0


def test_new_instruction_does_not_answer_an_unresolved_reference_question() -> None:
    """Found with qwen3:4b: an unrelated override completed a pending 'find Zone C' question."""
    import json

    from missionstate.parsing import ScriptedProvider, StructuredOutputInterpreter

    first = json.dumps(
        {
            "intent": "instruct",
            "operation": "ADD",
            "items": [{"action": "survey", "target": {"text": "Zone C", "kind_hint": "zone"}}],
        }
    )
    second = json.dumps(
        {
            "intent": "revise",
            "operation": "OVERRIDE",
            "items": [
                {"action": "override", "reference": "that restriction", "precedence": "override"}
            ],
        }
    )
    o = MissionOrchestrator(StructuredOutputInterpreter(ScriptedProvider([first, second])))
    sid = o.create_session().session_id
    assert o.submit(sid, "Survey Zone C.").status is TurnStatus.NEEDS_CLARIFICATION
    r = o.submit(sid, "Override that restriction.")
    assert "Zone C" not in r.message and o.state(sid).state_version == 0


def test_resource_metadata_does_not_leak_into_task_parameters() -> None:
    """Found in the AERIS Mission State view: the task showed parameters {'kind': 'uav'}."""
    o = MissionOrchestrator(RuleBasedInterpreter())
    sid = o.create_session().session_id
    o.submit(sid, "Use UAV-1 to survey Zone A.")
    s = o.state(sid)
    assert s.tasks[0].parameters == {} and s.resources[0].kind.value == "uav"
    assert s.resources[0].assigned_task_ids == ("T-1",)
