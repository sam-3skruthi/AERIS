"""Thin adapter between Streamlit and the real ``MissionOrchestrator``.

No mission logic lives here: every command goes through the production orchestrator
(interpreter -> resolver -> validator -> state engine). The orchestrator is held in-process
(``st.cache_resource``); each browser session owns one orchestrator session.
"""

import os
from collections import Counter
from typing import Any

import streamlit as st

from missionstate.api.app import build_interpreter
from missionstate.orchestration import MissionOrchestrator, MissionSession, TurnRecord, TurnStatus
from missionstate.schema import MissionState

STATUS_KIND = {
    TurnStatus.COMMITTED: "ok", TurnStatus.NO_CHANGE: "info",
    TurnStatus.NEEDS_CLARIFICATION: "warn", TurnStatus.UNSUPPORTED: "warn",
    TurnStatus.NOT_UNDERSTOOD: "warn", TurnStatus.REJECTED_CONFLICT: "err",
    TurnStatus.ERROR: "err",
}  # fmt: skip
STATUS_LABEL = {
    TurnStatus.COMMITTED: "Committed", TurnStatus.NO_CHANGE: "No change",
    TurnStatus.NEEDS_CLARIFICATION: "Needs clarification", TurnStatus.UNSUPPORTED: "Unsupported",
    TurnStatus.NOT_UNDERSTOOD: "Not understood", TurnStatus.REJECTED_CONFLICT: "Rejected (conflict)",
    TurnStatus.ERROR: "Internal error",
}  # fmt: skip


@st.cache_resource(show_spinner="Starting mission backend…")
def get_orchestrator() -> MissionOrchestrator:
    return MissionOrchestrator(build_interpreter(os.environ.get("MISSIONSTATE_INTERPRETER")))


def interpreter_name() -> str:
    return str(getattr(get_orchestrator().interpreter, "name", "unknown"))


def new_session() -> MissionSession:
    s = get_orchestrator().create_session()
    st.session_state.sid = s.session_id
    st.session_state.last_turn = None
    return s


def session() -> MissionSession:
    orch = get_orchestrator()
    sid = st.session_state.get("sid")
    if sid:
        try:
            return orch.session(sid)
        except KeyError:  # orchestrator restarted
            pass
    return new_session()


def state() -> MissionState:
    return session().state


def history() -> list[TurnRecord]:
    return list(session().history)


def state_at(version: int) -> MissionState:
    return get_orchestrator().state_at(session().session_id, version)


def submit(text: str) -> TurnRecord:
    """Run one command through the real pipeline. State changes only via the engine."""
    s = session()
    rec = get_orchestrator().submit(s.session_id, text)
    st.session_state.last_turn = rec
    return rec


def mission_status(s: MissionSession) -> tuple[str, str]:
    """(label, kind) derived from the real session state (never invented)."""
    if s.context.pending is not None:
        return "Awaiting clarification", "warn"
    active = [t for t in s.state.tasks if t.status.value == "active"]
    if not active:
        return ("Empty" if s.state.state_version == 0 else "No active tasks"), "idle"
    return "Planning", "ok"


def name_of(state_: MissionState, ident: str | None) -> str:
    """Human label for an id (entity name when known)."""
    if not ident:
        return "—"
    for e in state_.spatial_entities:
        if e.entity_id == ident:
            return f"{e.name} ({ident})"
    return ident


def counts(recs: list[TurnRecord]) -> Counter[str]:
    return Counter(r.status.value for r in recs)


def dump(obj: Any) -> Any:
    return obj.model_dump(mode="json") if hasattr(obj, "model_dump") else obj
