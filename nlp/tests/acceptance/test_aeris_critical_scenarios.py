"""The 15 critical behavioural scenarios (AERIS completion mission) through the production
orchestrator: strict references, SQLite store. Each test asserts decision and effect."""

import json
from pathlib import Path

import httpx

from missionstate.orchestration import MissionOrchestrator, SessionStore, TurnStatus
from missionstate.parsing import (
    RuleBasedInterpreter,
    ScriptedProvider,
    StructuredOutputInterpreter,
)
from missionstate.parsing.ollama import OllamaConfig, OllamaProvider


def app(tmp_path: Path | None = None) -> tuple[MissionOrchestrator, str]:
    store = SessionStore(tmp_path / "s.db") if tmp_path else None
    o = MissionOrchestrator(RuleBasedInterpreter(), store=store, strict_salience=True)
    return o, o.create_session().session_id


def versions(o: MissionOrchestrator, s: str) -> int:
    return o.state(s).state_version


def test_01_add_survey_task() -> None:
    o, s = app()
    r = o.submit(s, "Survey Zone A.")
    assert r.status is TurnStatus.COMMITTED and o.state(s).tasks[0].action.value == "survey"
    assert r.diff is not None and "T-1" in r.diff.added and r.version_after == 1


def test_02_assign_declared_uav_resource() -> None:
    o, s = app()
    o.submit(s, "Survey Zone A.")
    assert o.submit(s, "Assign UAV-1 to that.").status is TurnStatus.COMMITTED
    res = o.state(s).resources[0]
    assert (res.name, res.assigned_task_ids) == ("UAV-1", ("T-1",))
    o2, s2 = app()
    o2.submit(
        s2, "Use UAV-2 to survey Zone B."
    )  # declared + task in one instruction, nothing dropped
    st = o2.state(s2)
    assert st.resources[0].assigned_task_ids == ("T-1",) and st.tasks[0].parameters == {}


def test_03_modify_existing_task() -> None:
    o, s = app()
    o.submit(s, "Survey Zone A.")
    o.submit(s, "Make that the highest priority.")
    assert o.state(s).tasks[0].priority == 1


def test_04_remove_uniquely_identified_task() -> None:
    o, s = app()
    o.submit(s, "Survey Zone A.")
    o.submit(s, "Patrol Zone B.")
    assert o.submit(s, "Cancel the survey.").status is TurnStatus.COMMITTED
    assert [t.status.value for t in o.state(s).tasks] == ["cancelled", "active"]


def test_05_explicit_override_of_a_restriction() -> None:
    o, s = app()
    o.submit(s, "Do not enter Zone Red.")
    assert o.submit(s, "Enter Zone Red.").status is TurnStatus.REJECTED_CONFLICT
    assert o.submit(s, "Override that restriction.").status is TurnStatus.COMMITTED
    assert o.state(s).constraints[0].status.value == "overridden"
    assert o.submit(s, "Enter Zone Red.").status is TurnStatus.COMMITTED


def test_06_ambiguous_reference_requires_clarification() -> None:
    o, s = app()
    o.submit(s, "Survey Zone A and patrol Zone B.")
    v = versions(o, s)
    r = o.submit(s, "Move that one to Zone C.")
    assert r.status is TurnStatus.NEEDS_CLARIFICATION and versions(o, s) == v


def test_07_conflicting_instruction_rejected_without_mutation() -> None:
    o, s = app()
    o.submit(s, "Do not enter Zone Red.")
    before = o.state(s)
    r = o.submit(s, "Enter Zone Red.")
    assert r.status is TurnStatus.REJECTED_CONFLICT and o.state(s) is before
    assert r.conflicts[0].type.value == "constraint_conflict"


def test_08_unsupported_concept_is_unsupported_not_noop() -> None:
    o, s = app()
    r = o.submit(s, "Deploy the ground robots to Zone A.")
    assert r.status is TurnStatus.UNSUPPORTED and r.status is not TurnStatus.NO_CHANGE
    assert versions(o, s) == 0


def test_09_valid_request_with_no_effect_is_no_change() -> None:
    o, s = app()
    o.submit(s, "Survey Zone A.")
    o.submit(s, "Make that the highest priority.")
    v = versions(o, s)
    r = o.submit(s, "Make that the highest priority.")  # already holds
    assert r.status is TurnStatus.NO_CHANGE and versions(o, s) == v
    assert o.submit(s, "Okay, keep the plan.").status is TurnStatus.NO_CHANGE


def test_10_multi_turn_reference_resolution() -> None:
    o, s = app()
    o.submit(s, "Survey Zone A.")
    o.submit(s, "Patrol Zone B.")
    assert o.submit(s, "Move that one to Zone A.").resolved_ids == ("T-2", "Z-A")
    assert next(t for t in o.state(s).tasks if t.task_id == "T-2").target == "Z-A"


def test_11_temporal_dependency() -> None:
    o, s = app()
    o.submit(s, "Survey Zone A.")
    assert o.submit(s, "Patrol Zone B after the survey.").status is TurnStatus.COMMITTED
    d = o.state(s).dependencies[0]
    assert (d.predecessor_task_id, d.successor_task_id) == ("T-1", "T-2")
    assert {e.entity_id for e in o.state(s).spatial_entities} == {"Z-A", "Z-B"}


def test_12_multiple_candidate_entities() -> None:
    o, s = app()
    for t in ("Survey Zone A.", "Survey Zone B.", "Do not enter Zone Red."):
        o.submit(s, t)
    r = o.submit(s, "Cancel the survey.")  # two surveys exist
    assert r.status is TurnStatus.NEEDS_CLARIFICATION and "T-1" in r.message and "T-2" in r.message
    assert all(t.status.value == "active" for t in o.state(s).tasks)


def test_13_malformed_and_hallucinated_llm_output() -> None:
    bad = StructuredOutputInterpreter(ScriptedProvider(["{broken", "also broken"]))
    o = MissionOrchestrator(bad)
    s = o.create_session().session_id
    assert o.submit(s, "Survey Zone A.").status is TurnStatus.NOT_UNDERSTOOD
    halluc = json.dumps({"intent": "instruct", "operation": "ADD", "items": [
        {"action": "teleport", "target": {"text": "Zone A", "kind_hint": "zone", "declared": True}},
    ]})  # fmt: skip
    o2 = MissionOrchestrator(StructuredOutputInterpreter(ScriptedProvider([halluc])))
    s2 = o2.create_session().session_id
    assert o2.submit(s2, "Teleport to Zone A.").status is TurnStatus.UNSUPPORTED
    assert versions(o, s) == 0 and versions(o2, s2) == 0


def test_14_provider_unavailable() -> None:
    class Down:
        def post(self, *a: object, **k: object) -> httpx.Response:
            raise httpx.ConnectError("refused")

    interp = StructuredOutputInterpreter(
        OllamaProvider(OllamaConfig(model="m", host="http://x"), client=Down())
    )
    o = MissionOrchestrator(interp)
    s = o.create_session().session_id
    r = o.submit(s, "Survey Zone A.")
    assert (
        r.status is TurnStatus.NOT_UNDERSTOOD and versions(o, s) == 0
    )  # never reported as a success


def test_15_restart_and_persistence(tmp_path: Path) -> None:
    o, s = app(tmp_path)
    for t in (
        "Survey Zone A.",
        "Patrol Zone B.",
        "Make that the highest priority.",
        "Do not enter Zone Red.",
    ):
        o.submit(s, t)
    state, hist = o.state(s), o.history(s)
    o.store.close()  # type: ignore[union-attr]
    o2 = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(tmp_path / "s.db"))
    assert o2.state(s) == state and o2.history(s) == hist
    assert o2.session(s).strict_salience is True
    assert (
        o2.submit(s, "Enter Zone Red.").status is TurnStatus.REJECTED_CONFLICT
    )  # constraint survived
