"""Hardening added in the AERIS completion mission: strict salience, NO_OP guard, explicit OVERRIDE,
mode persistence, LLM attempt logging, hallucinated output, provider failure."""

import json
from pathlib import Path

import httpx
import pytest

from missionstate.context import ContextResolver, SessionContext
from missionstate.orchestration import MissionOrchestrator, SessionStore, TurnStatus
from missionstate.parsing import (
    ParserError,
    RuleBasedInterpreter,
    ScriptedProvider,
    StructuredOutputInterpreter,
)
from missionstate.parsing.ollama import OllamaConfig, OllamaProvider


def structured(*outputs: str) -> MissionOrchestrator:
    return MissionOrchestrator(StructuredOutputInterpreter(ScriptedProvider(list(outputs))))


def turn(**kw: object) -> str:
    return json.dumps({"intent": "instruct", **kw})


# --- strict salience ---------------------------------------------------------------------


def test_strict_mode_asks_instead_of_reaching_back_to_an_older_turn() -> None:
    o = MissionOrchestrator(RuleBasedInterpreter(), strict_salience=True)
    s = o.create_session().session_id
    for t in ("Survey Zone A.", "Patrol Zone B.", "Do not enter Zone Red."):
        assert o.submit(s, t).status is TurnStatus.COMMITTED
    r = o.submit(s, "Cancel that.")  # last turn touched only a restriction; two tasks remain
    assert r.status is TurnStatus.NEEDS_CLARIFICATION and "Which task" in r.message
    assert all(t.status.value == "active" for t in o.state(s).tasks)


def test_strict_mode_still_resolves_the_task_just_discussed() -> None:
    o = MissionOrchestrator(RuleBasedInterpreter(), strict_salience=True)
    s = o.create_session().session_id
    o.submit(s, "Survey Zone A.")
    o.submit(s, "Patrol Zone B.")
    assert o.submit(s, "Make that the highest priority.").resolved_ids == ("T-2",)


def test_lenient_mode_keeps_dataset_policy() -> None:
    o = MissionOrchestrator(RuleBasedInterpreter(), strict_salience=False)
    s = o.create_session().session_id
    for t in ("Survey Zone A.", "Patrol Zone B.", "Do not enter Zone Red."):
        o.submit(s, t)
    assert o.submit(s, "Cancel that.").status is TurnStatus.COMMITTED


def test_resolver_mode_survives_restart(tmp_path: Path) -> None:
    db = tmp_path / "m.db"
    a = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db), strict_salience=True)
    sid = a.create_session().session_id
    for t in ("Survey Zone A.", "Patrol Zone B.", "Do not enter Zone Red."):
        a.submit(sid, t)
    a.store.close()  # type: ignore[union-attr]
    b = MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db), strict_salience=False)
    assert b.session(sid).strict_salience is True  # stored mode wins over the new default
    assert b.submit(sid, "Cancel that.").status is TurnStatus.NEEDS_CLARIFICATION


def test_old_database_without_mode_column_is_migrated(tmp_path: Path) -> None:
    import sqlite3

    db = tmp_path / "old.db"
    c = sqlite3.connect(db)
    c.executescript(
        "CREATE TABLE sessions (session_id TEXT PRIMARY KEY, created_utc TEXT NOT NULL,"
        " interpreter TEXT NOT NULL);"
        "CREATE TABLE turns (session_id TEXT, turn_id INTEGER, record_json TEXT,"
        " PRIMARY KEY (session_id, turn_id));"
        "CREATE TABLE states (session_id TEXT, version INTEGER, state_json TEXT,"
        " PRIMARY KEY (session_id, version));"
    )
    c.commit()
    c.close()
    SessionStore(db)  # must not raise
    c = sqlite3.connect(db)
    assert "strict_salience" in {r[1] for r in c.execute("PRAGMA table_info(sessions)")}


# --- NO_OP guard ------------------------------------------------------------------------------


def test_llm_noop_for_a_real_instruction_becomes_clarification_not_success() -> None:
    o = structured(turn(intent="acknowledge", operation="NO_OP", items=[]))
    s = o.create_session().session_id
    r = o.submit(s, "Survey the harbour zone Delta.")
    assert r.status is TurnStatus.NEEDS_CLARIFICATION and r.status is not TurnStatus.NO_CHANGE
    assert r.error and "downgraded" in r.error


def test_genuine_acknowledgement_is_still_no_change() -> None:
    o = structured(turn(intent="acknowledge", operation="NO_OP", items=[]))
    s = o.create_session().session_id
    assert o.submit(s, "Okay, keep the plan.").status is TurnStatus.NO_CHANGE


# --- explicit OVERRIDE ------------------------------------------------------------------------


def test_override_label_without_supersession_language_does_not_override() -> None:
    o = structured(
        turn(
            operation="ADD",
            items=[{"constraint": "do not enter", "negated": True,
                    "target": {"text": "Zone Red", "kind_hint": "zone", "declared": True}}],
        ),
        turn(
            intent="revise",
            operation="OVERRIDE",
            items=[{"action": "remove", "reference": "that restriction"}],
        ),
    )  # fmt: skip
    s = o.create_session().session_id
    o.submit(s, "Do not enter Zone Red.")
    r = o.submit(s, "Remove that restriction.")
    assert all(c.status.value != "overridden" for c in o.state(s).constraints)
    assert r.status in (
        TurnStatus.COMMITTED,
        TurnStatus.UNSUPPORTED,
        TurnStatus.NEEDS_CLARIFICATION,
    )


# --- LLM failure modes ------------------------------------------------------------------------


def test_hallucinated_action_and_kind_are_unsupported_not_committed() -> None:
    o = structured(turn(operation="ADD", items=[{"action": "teleport",
        "target": {"text": "Zone A", "kind_hint": "zone", "declared": True}}]))  # fmt: skip
    s = o.create_session().session_id
    r = o.submit(s, "Teleport to Zone A.")
    assert r.status is TurnStatus.UNSUPPORTED and o.state(s).state_version == 0


def test_garbage_output_is_not_understood_and_state_unchanged() -> None:
    o = structured("not json at all", "{still: broken")
    s = o.create_session().session_id
    r = o.submit(s, "Survey Zone A.")
    assert r.status is TurnStatus.NOT_UNDERSTOOD and o.state(s).state_version == 0


def test_provider_unavailable_is_contained_and_not_retried() -> None:
    class Down:
        calls = 0

        def post(self, *a: object, **k: object) -> httpx.Response:
            Down.calls += 1
            raise httpx.ConnectError("refused")

    prov = OllamaProvider(OllamaConfig(model="m", host="http://x"), client=Down())
    interp = StructuredOutputInterpreter(prov)
    o = MissionOrchestrator(interp)
    s = o.create_session().session_id
    r = o.submit(s, "Survey Zone A.")
    assert r.status is TurnStatus.NOT_UNDERSTOOD and "ProviderError" in (r.error or "")
    assert Down.calls == 1 and interp.last_attempts == 1  # transport failure: no retry storm
    assert o.state(s).state_version == 0


def test_attempt_and_raw_output_are_logged_for_the_evaluation() -> None:
    good = turn(operation="ADD", items=[{"action": "survey",
        "target": {"text": "Zone A", "kind_hint": "zone", "declared": True}}])  # fmt: skip
    interp = StructuredOutputInterpreter(ScriptedProvider(["oops", good]))
    from missionstate.schema import InterpretationContext

    interp.interpret("Survey Zone A.", 1, InterpretationContext.empty())
    assert interp.last_attempts == 2 and interp.last_raw == good
    bad = StructuredOutputInterpreter(ScriptedProvider(["x", "y"]))
    with pytest.raises(ParserError) as ei:
        bad.interpret("Survey Zone A.", 1, InterpretationContext.empty())
    assert ei.value.attempts == 2


def test_default_resolver_is_lenient_for_evaluation() -> None:
    assert ContextResolver().strict_salience is False
    assert SessionContext.start("M").state.state_version == 0


def test_strict_mode_new_instruction_is_not_consumed_as_clarification_answer() -> None:
    o = MissionOrchestrator(RuleBasedInterpreter(), strict_salience=True)
    s = o.create_session().session_id
    o.submit(s, "Survey Zone A and patrol Zone B.")
    assert o.submit(s, "Move that one to Zone C.").status is TurnStatus.NEEDS_CLARIFICATION
    r = o.submit(s, "Deploy the ground robots to Zone A.")  # mentions Zone A, but is a new request
    assert r.status is TurnStatus.UNSUPPORTED and o.state(s).state_version == 1
    # a genuine bare answer still completes a pending question
    o.submit(s, "Move that one to Zone C.")
    assert o.submit(s, "The patrol.").status is TurnStatus.COMMITTED
