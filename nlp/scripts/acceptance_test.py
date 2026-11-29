"""End-to-end acceptance gate against the REAL application (API process + Streamlit AppTest).

    .venv/bin/python scripts/acceptance_test.py [--interpreter rules|ollama] [--voice-wav file.wav]

Starts the API as a subprocess with a temporary SQLite file, drives every principal workflow over
HTTP, restarts the API process, verifies persistence, then drives the Streamlit UI headlessly.
Exit code 0 only if every check passes. Prints one PASS/FAIL line per check.
"""

import argparse
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import httpx

PORT = 8765
BASE = f"http://127.0.0.1:{PORT}"
results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    print(("PASS" if ok else "FAIL"), name, detail, flush=True)


def start_api(db: str, interpreter: str) -> subprocess.Popen[bytes]:
    env = {**os.environ, "MISSIONSTATE_DB": db, "MISSIONSTATE_INTERPRETER": interpreter}
    p = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "missionstate.api.app:create_app", "--factory",
         "--port", str(PORT), "--log-level", "warning"], env=env)  # fmt: skip
    for _ in range(60):
        try:
            if httpx.get(f"{BASE}/health", timeout=1).status_code == 200:
                return p
        except httpx.HTTPError:
            time.sleep(0.5)
    p.kill()
    raise RuntimeError("API did not start")


def say(sid: str, text: str, **kw: object) -> dict:  # type: ignore[type-arg]
    r = httpx.post(f"{BASE}/sessions/{sid}/instructions", json={"text": text, **kw}, timeout=300)
    r.raise_for_status()
    return r.json()  # type: ignore[no-any-return]


def state(sid: str, version: int | None = None) -> dict:  # type: ignore[type-arg]
    params = {} if version is None else {"version": version}
    return httpx.get(f"{BASE}/sessions/{sid}/state", params=params, timeout=30).json()  # type: ignore[no-any-return]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--interpreter", default="rules")
    ap.add_argument("--voice-wav", type=Path)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp()
    db = str(Path(tmp) / "acceptance.sqlite3")
    api = start_api(db, a.interpreter)
    try:
        h = httpx.get(f"{BASE}/health").json()
        check("API starts; interpreter", True, h["interpreter"])
        sid = httpx.post(f"{BASE}/sessions").json()["session_id"]

        r = say(sid, "Survey Zone A.")
        check(
            "2 valid instruction committed", r["status"] == "COMMITTED" and r["version_after"] == 1
        )
        say(sid, "Patrol Zone B.")
        r = say(sid, "Make that the highest priority.")
        check("3/4 follow-up reference modifies existing task",
              r["status"] == "COMMITTED" and r["resolved_ids"] == ["T-2"]
              and next(t for t in state(sid)["tasks"] if t["task_id"] == "T-2")["priority"] == 1)  # fmt: skip

        say(sid, "Do not enter Zone Red.")
        v = state(sid)["state_version"]
        r = say(sid, "Enter Zone Red.")
        check("5 conflict rejected, state unchanged",
              r["status"] == "REJECTED_CONFLICT" and state(sid)["state_version"] == v)  # fmt: skip

        sid2 = httpx.post(f"{BASE}/sessions").json()["session_id"]
        say(sid2, "Survey Zone A and patrol Zone B.")
        v2 = state(sid2)["state_version"]
        r = say(sid2, "Move that one to Zone C.")
        check("6 ambiguity -> clarification, state unchanged",
              r["status"] == "NEEDS_CLARIFICATION" and state(sid2)["state_version"] == v2)  # fmt: skip
        r = say(sid2, "The patrol.")
        check("6b clarification answer completes the instruction", r["status"] == "COMMITTED")

        r = say(sid, "Cancel the survey.")
        check("7 remove uniquely identified task",
              r["status"] == "COMMITTED"
              and next(t for t in state(sid)["tasks"] if t["task_id"] == "T-1")["status"] == "cancelled")  # fmt: skip

        r = say(sid, "Override that restriction.")
        check("8 explicit override", r["status"] == "COMMITTED"
              and state(sid)["constraints"][0]["status"] == "overridden")  # fmt: skip
        r = say(sid, "Enter Zone Red.")
        check("8b task allowed after override", r["status"] == "COMMITTED")

        v = state(sid)["state_version"]
        r = say(sid, "Deploy the ground robots to Zone A.")
        check("9 unsupported not a no-op, state unchanged",
              r["status"] == "UNSUPPORTED" and state(sid)["state_version"] == v)  # fmt: skip

        r = say(sid, "Use UAV-1 to survey Zone C.")
        s = state(sid)
        check("resource not dropped, no bogus entity",
              r["status"] == "COMMITTED" and any(x["name"] == "UAV-1" for x in s["resources"])
              and not any("UAV" in e["entity_id"] for e in s["spatial_entities"]))  # fmt: skip

        hist = httpx.get(f"{BASE}/sessions/{sid}/history").json()
        versions = [x["version_after"] for x in hist]
        check("10 versioning + history monotone", versions == sorted(versions) and len(hist) >= 9,
              f"{len(hist)} turns, final v{state(sid)['state_version']}")  # fmt: skip
        check("10b historical version retrievable", state(sid, 1)["state_version"] == 1)

        if a.voice_wav:
            from missionstate.speech import Transcriber

            text = Transcriber().transcribe(a.voice_wav.read_bytes())
            check("12 Whisper transcription", bool(text), repr(text))
            edited = text.strip(" .").lower().replace("zone a", "Zone D") + "."
            r = say(sid, edited, input_source="voice", raw_transcript=text)
            h = httpx.get(f"{BASE}/sessions/{sid}/history").json()[-1]
            check("12b edited transcript goes through the same pipeline; provenance kept",
                  h["input_source"] == "voice" and h["raw_transcript"] == text
                  and r["validation"] is not None, f"{edited!r} -> {r['status']}")  # fmt: skip

        before = (state(sid), httpx.get(f"{BASE}/sessions/{sid}/history").json())
        api.terminate()
        api.wait(timeout=20)
        api = start_api(db, a.interpreter)  # 11 restart
        after = (state(sid), httpx.get(f"{BASE}/sessions/{sid}/history").json())
        check("11 persistence: state identical after restart", before[0] == after[0])
        check("11b persistence: history identical after restart", before[1] == after[1])
        r = say(sid, "Make that task top priority.")
        check("11c context survives restart", r["status"] in ("COMMITTED", "NEEDS_CLARIFICATION"),
              r["status"])  # fmt: skip

        from streamlit.testing.v1 import AppTest

        os.environ["MISSIONSTATE_API"] = BASE
        app = str(Path(__file__).resolve().parents[1] / "src/missionstate/ui/streamlit_app.py")
        nav = ["Mission Control", "Mission State", "Decision Trace", "Mission History",
               "Research Lab"]  # fmt: skip
        ui_sid = httpx.post(f"{BASE}/sessions").json()["session_id"]
        at = AppTest.from_file(app, default_timeout=120)
        at.query_params["session"] = ui_sid
        at.run()
        check("13 UI loads without exception", not at.exception)

        def ui_send(text: str) -> str:
            at.text_input[0].set_value(text)
            next(b for b in at.button if b.label == "Send instruction").click()
            at.run()
            return "\n".join(m.value for m in at.markdown)

        ui_send("Patrol Zone E.")
        check("13b UI instruction reaches backend state",
              any(e["name"] == "Zone E" for e in state(ui_sid)["spatial_entities"]))  # fmt: skip
        ui_send("Do not enter Zone Q.")
        shown = ui_send("Enter Zone Q.")
        check("13c UI shows conflict rejection; state unchanged",
              "constraint_conflict" in shown and state(ui_sid)["state_version"] == 2)  # fmt: skip
        ok = True
        for page in nav:
            at.radio(key="page").set_value(page).run()
            ok = ok and not at.exception
        check("13d all five AERIS destinations render", ok)
    finally:
        api.terminate()
    bad = [n for n, ok, _ in results if not ok]
    print(f"\n{len(results) - len(bad)}/{len(results)} checks passed; failed: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
