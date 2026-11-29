"""AERIS frontend integration: the real Streamlit script driven headlessly (AppTest) against a REAL
API subprocess with a temporary SQLite database. No mocks of the backend."""

import os
import re
import socket
import subprocess
import sys
import time
from collections.abc import Iterator
from pathlib import Path

import httpx
import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[2] / "src/missionstate/ui/streamlit_app.py")
NAV = [
    "Mission Control", "Mission State", "Decision Trace",
    "Mission History", "Research Lab",
]  # fmt: skip


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def start_api(db: Path, port: int) -> subprocess.Popen[bytes]:
    env = {**os.environ, "MISSIONSTATE_DB": str(db), "MISSIONSTATE_INTERPRETER": "rules"}
    p = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "missionstate.api.app:create_app", "--factory",
         "--port", str(port), "--log-level", "warning"], env=env)  # fmt: skip
    for _ in range(80):
        try:
            if httpx.get(f"http://127.0.0.1:{port}/health", timeout=1).status_code == 200:
                return p
        except httpx.HTTPError:
            time.sleep(0.25)
    p.kill()
    raise RuntimeError("API did not start")


@pytest.fixture(scope="module")
def backend(tmp_path_factory: pytest.TempPathFactory) -> Iterator[dict]:  # type: ignore[type-arg]
    db = tmp_path_factory.mktemp("aeris") / "ui.sqlite3"
    port = free_port()
    proc = start_api(db, port)
    state = {"db": db, "port": port, "proc": proc, "base": f"http://127.0.0.1:{port}"}
    yield state
    state["proc"].terminate()
    state["proc"].wait(timeout=20)


def api(backend: dict, method: str, path: str, **kw):  # type: ignore[no-untyped-def,type-arg]
    return httpx.request(method, backend["base"] + path, timeout=60, **kw).json()


def new_session(backend: dict, *texts: str) -> str:  # type: ignore[type-arg]
    sid = api(backend, "POST", "/sessions")["session_id"]
    for t in texts:
        api(backend, "POST", f"/sessions/{sid}/instructions", json={"text": t})
    return sid


def open_app(backend: dict, sid: str, page: str = "Mission Control") -> AppTest:  # type: ignore[type-arg]
    os.environ["MISSIONSTATE_API"] = backend["base"]
    at = AppTest.from_file(APP, default_timeout=90)
    at.query_params["session"] = sid
    at.run()
    if page != NAV[0]:
        at.radio(key="page").set_value(page).run()
    return at


def md(at: AppTest) -> str:
    return "\n".join(m.value for m in at.markdown)


def send(at: AppTest, text: str) -> None:
    at.text_input[0].set_value(text)
    next(b for b in at.button if b.label == "Send instruction").click()
    at.run()


def html_text(at: AppTest) -> str:
    """Rendered markdown without tags, so assertions read like what the operator sees."""
    return re.sub(r"<[^>]+>", " ", md(at))


def test_all_five_destinations_render_real_data(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(
        backend,
        "Use UAV-1 to survey Zone A.",
        "Patrol Zone B after the survey.",
        "Do not enter Zone Red.",
        "Enter Zone Red.",
    )
    for page in NAV:
        at = open_app(backend, sid, page)
        assert not at.exception, (page, [e.value for e in at.exception])
        assert "typed, versioned mission state" in md(at)  # purpose is on every page
    home = md(open_app(backend, sid))
    assert 'Mission version</div><div class="v">v3' in home
    assert 'Active restrictions</div><div class="v">1' in home
    assert "Survey Zone A" in home and "UAV-1" in home
    state_page = md(open_app(backend, sid, "Mission State"))
    assert "Starts after" in state_page and "Restrictions" in state_page
    trace = md(open_app(backend, sid, "Decision Trace"))
    assert "Deterministic validation" in trace and "INVALID_REQUEST" in trace
    assert "References" in trace
    assert "survives application restarts" in md(open_app(backend, sid, "Mission History"))
    lab = md(open_app(backend, sid, "Research Lab"))
    assert "not fresh model output" in lab and "PLANNED: not collected" in lab


@pytest.mark.parametrize(
    ("text", "label", "changed"),
    [
        ("Survey Zone C.", "Committed", True),
        ("Enter Zone Red.", "Rejected (conflict)", False),
        ("Move that one to Zone C.", "Needs clarification", False),
        ("Deploy the ground robots to Zone A.", "Rejected (unsupported)", False),
        ("Okay.", "No change", False),
    ],
)
def test_outcome_card_states_result_reason_and_version(
    backend: dict, text: str, label: str, changed: bool  # type: ignore[type-arg]
) -> None:
    sid = new_session(backend, "Survey Zone A and patrol Zone B.", "Do not enter Zone Red.")
    before = api(backend, "GET", f"/sessions/{sid}/state")
    at = open_app(backend, sid)
    send(at, text)
    after = api(backend, "GET", f"/sessions/{sid}/state")
    shown = html_text(at)
    assert label in shown and "Why" in shown
    if changed:
        assert after["state_version"] == before["state_version"] + 1
        assert "Mission state changed" in shown and "What changed" in shown
    else:
        assert after == before
        assert "Mission state did not change" in shown


def test_text_command_goes_through_backend_and_ui_shows_real_result(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(backend)
    at = open_app(backend, sid)
    send(at, "Survey Zone A.")
    state = api(backend, "GET", f"/sessions/{sid}/state")
    assert state["state_version"] == 1 and state["tasks"][0]["action"] == "survey"
    assert "New task T-1: survey Zone A" in md(at) and "Committed" in md(at)


def test_conflict_is_displayed_and_does_not_mutate_state(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(backend, "Do not enter Zone Red.")
    at = open_app(backend, sid)
    send(at, "Enter Zone Red.")
    assert api(backend, "GET", f"/sessions/{sid}/state")["state_version"] == 1
    assert "constraint_conflict" in md(at) and "Rejected" in md(at)


def test_ambiguity_banner_and_unsupported_label(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(backend, "Survey Zone A and patrol Zone B.")
    at = open_app(backend, sid)
    send(at, "Move that one to Zone C.")
    assert "Awaiting your answer" in md(at) and "Which task" in md(at)
    assert api(backend, "GET", f"/sessions/{sid}/state")["state_version"] == 1
    send(at, "Deploy the ground robots to Zone A.")
    assert (
        "Rejected (unsupported)" in md(at)
        and api(backend, "GET", f"/sessions/{sid}/state")["state_version"] == 1
    )


def test_no_duplicate_submission_on_reruns(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(backend)
    at = open_app(backend, sid)
    send(at, "Survey Zone A.")
    at.run()
    at.run()
    assert len(api(backend, "GET", f"/sessions/{sid}/history")) == 1


def test_example_button_uses_real_pipeline(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(backend)
    at = open_app(backend, sid)
    ex = next(b for b in at.button if b.label == "Survey Zone A.")
    ex.click()
    at.run()
    assert api(backend, "GET", f"/sessions/{sid}/state")["tasks"][0]["target"] == "Z-A"


def test_instruction_text_is_html_escaped(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(backend)
    at = open_app(backend, sid)
    send(at, "<script>alert(1)</script> survey Zone A")
    text = md(at)
    assert "<script>" not in text and "&lt;script&gt;" in text


def test_session_resumes_after_api_restart(backend: dict) -> None:  # type: ignore[type-arg]
    sid = new_session(
        backend, "Survey Zone A.", "Patrol Zone B.", "Make that the highest priority."
    )
    backend["proc"].terminate()
    backend["proc"].wait(timeout=20)
    backend["proc"] = start_api(backend["db"], backend["port"])
    at = open_app(backend, sid)
    assert not at.exception
    assert "priority changed from none to 1" in md(at)  # persisted history shown after restart
    send(at, "Cancel the survey.")
    assert api(backend, "GET", f"/sessions/{sid}/state")["state_version"] == 4


def test_backend_unavailable_is_reported_and_research_still_works() -> None:
    os.environ["MISSIONSTATE_API"] = f"http://127.0.0.1:{free_port()}"
    at = AppTest.from_file(APP, default_timeout=60).run()
    assert [e.value for e in at.error] and "Backend unavailable" in at.error[0].value
    at.radio(key="page").set_value("Research Lab").run()
    assert not at.exception and "not fresh model output" in md(at)


def test_session_switch_does_not_silently_replace(backend: dict) -> None:  # type: ignore[type-arg]
    a = new_session(backend, "Survey Zone A.")
    b = new_session(backend, "Patrol Zone B.")
    at = open_app(backend, a)
    assert at.session_state["sid"] == a
    at.selectbox(key="switch_target").set_value(b)
    next(x for x in at.button if x.label == "Switch session").click()
    at.run()
    assert at.session_state["sid"] == b
    assert api(backend, "GET", f"/sessions/{a}/state")["state_version"] == 1  # old session intact
