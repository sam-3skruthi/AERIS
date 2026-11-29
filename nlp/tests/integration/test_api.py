"""FastAPI endpoints over the production orchestrator (in-process TestClient)."""

from fastapi.testclient import TestClient

from missionstate.api.app import create_app
from missionstate.orchestration import MissionOrchestrator
from missionstate.parsing import RuleBasedInterpreter


def client() -> TestClient:
    return TestClient(create_app(MissionOrchestrator(RuleBasedInterpreter())))


def test_full_flow_state_history_diffs_and_versions() -> None:
    c = client()
    sid = c.post("/sessions").json()["session_id"]
    r = c.post(f"/sessions/{sid}/instructions", json={"text": "Survey Zone A."}).json()
    assert r["status"] == "COMMITTED" and r["version_after"] == 1
    c.post(f"/sessions/{sid}/instructions", json={"text": "Make that the highest priority."})
    bad = c.post(f"/sessions/{sid}/instructions", json={"text": "banana"}).json()
    assert bad["status"] == "NOT_UNDERSTOOD"
    state = c.get(f"/sessions/{sid}/state").json()
    assert state["state_version"] == 2 and state["tasks"][0]["priority"] == 1
    assert (
        c.get(f"/sessions/{sid}/state", params={"version": 1}).json()["tasks"][0]["priority"]
        is None
    )
    assert len(c.get(f"/sessions/{sid}/history").json()) == 3
    assert len(c.get(f"/sessions/{sid}/diffs").json()) == 2


def test_conflict_is_reported_and_state_unchanged() -> None:
    c = client()
    sid = c.post("/sessions").json()["session_id"]
    c.post(f"/sessions/{sid}/instructions", json={"text": "Do not enter Zone Red."})
    r = c.post(f"/sessions/{sid}/instructions", json={"text": "Enter Zone Red."}).json()
    assert r["status"] == "REJECTED_CONFLICT" and r["conflicts"][0]["type"] == "constraint_conflict"
    assert c.get(f"/sessions/{sid}/state").json()["state_version"] == 1


def test_voice_source_is_preserved_in_history() -> None:
    c = client()
    sid = c.post("/sessions").json()["session_id"]
    c.post(
        f"/sessions/{sid}/instructions",
        json={"text": "Survey Zone A.", "input_source": "voice", "raw_transcript": "survey zone a"},
    )
    h = c.get(f"/sessions/{sid}/history").json()[0]
    assert h["input_source"] == "voice" and h["raw_transcript"] == "survey zone a"
    assert h["status"] == "COMMITTED"


def test_errors() -> None:
    c = client()
    assert c.get("/sessions/none/state").status_code == 404
    sid = c.post("/sessions").json()["session_id"]
    assert c.get(f"/sessions/{sid}/state", params={"version": 9}).status_code == 404
    assert c.post(f"/sessions/{sid}/instructions", json={"text": "x" * 6000}).status_code == 422
    assert c.get("/health").json()["status"] == "ok"


def test_list_sessions_and_persistence_through_api(tmp_path) -> None:  # type: ignore[no-untyped-def]
    from missionstate.orchestration import SessionStore

    db = tmp_path / "api.db"

    def mk() -> TestClient:
        return TestClient(
            create_app(MissionOrchestrator(RuleBasedInterpreter(), store=SessionStore(db)))
        )

    c1 = mk()
    sid = c1.post("/sessions").json()["session_id"]
    c1.post(f"/sessions/{sid}/instructions", json={"text": "Survey Zone A."})
    c1.post(f"/sessions/{sid}/instructions", json={"text": "Make that the highest priority."})
    c2 = mk()  # restart
    assert sid in c2.get("/sessions").json()
    assert c2.get(f"/sessions/{sid}/state").json()["state_version"] == 2
    assert len(c2.get(f"/sessions/{sid}/history").json()) == 2


def test_auto_mode_falls_back_and_says_so(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    from missionstate.api.app import build_interpreter

    monkeypatch.setenv("OLLAMA_HOST", "http://127.0.0.1:9")  # nothing listens here
    assert "fallback" in build_interpreter("auto").name


def test_context_endpoint_exposes_pending_clarification_and_mode() -> None:
    c = client()
    sid = c.post("/sessions").json()["session_id"]
    c.post(f"/sessions/{sid}/instructions", json={"text": "Survey Zone A and patrol Zone B."})
    ctx = c.get(f"/sessions/{sid}/context").json()
    assert ctx["pending_question"] is None and ctx["turns"] == 1 and ctx["state_version"] == 1
    assert ctx["strict_salience"] is True and ctx["interpreter"] == "rules"
    c.post(f"/sessions/{sid}/instructions", json={"text": "Move that one to Zone C."})
    assert "Which task" in c.get(f"/sessions/{sid}/context").json()["pending_question"]
    assert c.get("/sessions/none/context").status_code == 404
