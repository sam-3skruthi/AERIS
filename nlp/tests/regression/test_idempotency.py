"""A client that times out and resends must not apply an instruction twice."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from missionstate.api.app import create_app
from missionstate.orchestration import IdempotencyKeyReusedError, MissionOrchestrator, SessionStore
from missionstate.parsing import RuleBasedInterpreter
from missionstate.parsing.interpreter import ParserError

# "Make the survey higher priority" style requests are not naturally idempotent; a repeated
# resource assignment or declaration is rejected anyway, so count turns and versions instead.
TEXT = "Survey Zone A."


def orch(path: Path | None = None) -> MissionOrchestrator:
    return MissionOrchestrator(
        RuleBasedInterpreter(), store=None if path is None else SessionStore(path)
    )


def test_same_key_returns_the_first_record_and_adds_no_turn() -> None:
    o = orch()
    sid = o.create_session().session_id
    first = o.submit(sid, TEXT, idempotency_key="k1")
    again = o.submit(sid, TEXT, idempotency_key="k1")
    assert again == first and len(o.history(sid)) == 1 and o.state(sid).state_version == 1


def test_without_a_key_behaviour_is_unchanged() -> None:
    o = orch()
    sid = o.create_session().session_id
    o.submit(sid, TEXT)
    o.submit(sid, TEXT)
    assert len(o.history(sid)) == 2


def test_same_key_for_a_different_instruction_is_an_error_and_changes_nothing() -> None:
    o = orch()
    sid = o.create_session().session_id
    o.submit(sid, TEXT, idempotency_key="k1")
    with pytest.raises(IdempotencyKeyReusedError):
        o.submit(sid, "Patrol Zone B.", idempotency_key="k1")
    assert len(o.history(sid)) == 1 and o.state(sid).state_version == 1


def test_key_survives_a_restart(tmp_path: Path) -> None:
    a = orch(tmp_path / "s.sqlite3")
    sid = a.create_session().session_id
    first = a.submit(sid, TEXT, idempotency_key="k1")
    b = orch(tmp_path / "s.sqlite3")
    assert b.submit(sid, TEXT, idempotency_key="k1") == first
    assert len(b.history(sid)) == 1


def test_concurrent_resends_apply_once() -> None:
    o = orch()
    sid = o.create_session().session_id
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda _: o.submit(sid, TEXT, idempotency_key="k"), range(16)))
    assert len({r.turn_id for r in results}) == 1 and len(o.history(sid)) == 1


def test_a_transient_failure_is_not_cached() -> None:
    class Flaky:
        name = "flaky"

        def __init__(self) -> None:
            self.calls = 0
            self.rules = RuleBasedInterpreter()

        def interpret(self, *args):  # type: ignore[no-untyped-def]
            self.calls += 1
            if self.calls == 1:
                raise ParserError("runtime unreachable")
            return self.rules.interpret(*args)

    o = MissionOrchestrator(Flaky())
    sid = o.create_session().session_id
    assert o.submit(sid, TEXT, idempotency_key="k").version_after == 0
    assert o.submit(sid, TEXT, idempotency_key="k").version_after == 1


def test_api_header_is_optional_and_reuse_is_reported() -> None:
    client = TestClient(create_app(orch()))
    sid = client.post("/sessions").json()["session_id"]
    url = f"/sessions/{sid}/instructions"
    head = {"Idempotency-Key": "abc"}
    first = client.post(url, json={"text": TEXT}, headers=head).json()
    assert client.post(url, json={"text": TEXT}, headers=head).json() == first
    assert client.post(url, json={"text": "Patrol Zone B."}, headers=head).status_code == 422
    too_long = {"Idempotency-Key": "x" * 201}
    assert client.post(url, json={"text": TEXT}, headers=too_long).status_code == 422
    assert client.post(url, json={"text": "Patrol Zone B."}).status_code == 200
    assert len(client.get(f"/sessions/{sid}/history").json()) == 2


def test_api_configures_and_reports_the_uav_roster(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("MISSIONSTATE_UAV_ROSTER", "UAV-1, UAV-2")
    monkeypatch.setenv("MISSIONSTATE_DB", str(tmp_path / "api.sqlite3"))
    monkeypatch.setenv("MISSIONSTATE_INTERPRETER", "rules")
    client = TestClient(create_app())
    sid = client.post("/sessions").json()["session_id"]
    assert client.get(f"/sessions/{sid}/context").json()["uav_roster"] == ["UAV-1", "UAV-2"]
    rec = client.post(
        f"/sessions/{sid}/instructions", json={"text": "Use UAV-7 to survey Zone A."}
    ).json()
    assert rec["status"] == "NEEDS_CLARIFICATION" and rec["version_after"] == 0
