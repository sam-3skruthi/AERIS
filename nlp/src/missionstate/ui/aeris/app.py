"""AERIS application shell: header, navigation, session handling, page dispatch."""

import streamlit as st

from missionstate.ui.aeris import components as c
from missionstate.ui.aeris import theme
from missionstate.ui.aeris.client import Api, ApiError
from missionstate.ui.aeris.pages import (
    decision_trace,
    history,
    mission_control,
    mission_state,
    research,
)

NAV = ["Mission Control", "Mission State", "Decision Trace", "Mission History", "Research Lab"]
SESSION_KEYS = ("last_error", "unanswered", "transcript", "transcript_raw", "audio_hash", "voice_error")

PURPOSE = (
    "Tell AERIS how to revise a multi-UAV mission in plain English. It either applies the change "
    "to a typed, versioned mission state, rejects it with a reason, or asks you to clarify."
)
SCOPE = (
    "Research prototype for symbolic mission planning only. It does not fly, navigate or "
    "track any aircraft."
)


def _ensure_session(api: Api) -> str:
    sessions = api.sessions()
    sid = st.session_state.get("sid")
    if sid is None:
        wanted = st.query_params.get("session")
        if wanted in sessions:
            sid, how = wanted, "Resumed"
        elif sessions:
            sid, how = sessions[-1], "Resumed latest stored"
        else:
            sid, how = api.create_session()["session_id"], "Started new"
        st.session_state["sid"] = sid
        st.session_state["session_note"] = f"{how} session {sid}."
    if st.query_params.get("session") != sid:
        st.query_params["session"] = sid
    return str(sid)


def _activate(sid: str, note: str) -> None:
    st.session_state["sid"] = sid
    st.session_state["session_note"] = note
    for k in SESSION_KEYS:
        st.session_state.pop(k, None)
    st.query_params["session"] = sid
    st.rerun()


def _sidebar(
    api: Api, sid: str, interpreter: str, strict: bool, roster: list[str] | None
) -> None:
    with st.sidebar:
        c.heading("Mission session")
        c.rows(
            [
                ("Active", sid),
                ("Interpreter", interpreter),
                ("References", "strict" if strict else "lenient"),
            ],
            mono_values=True,
        )
        if roster is not None:
            c.rows([("Registered UAVs", ", ".join(roster) or "none")], mono_values=True)
        if st.session_state.get("session_note"):
            c.note(st.session_state["session_note"])
        if st.button("Start a new empty mission", key="new_session_btn", width="stretch"):
            new = api.create_session()["session_id"]
            _activate(new, f"Created new session {new}; {sid} remains stored.")
        others = [s for s in api.sessions() if s != sid]
        if others:
            target = st.selectbox("Stored sessions", others, key="switch_target")
            if st.button("Switch session", key="switch_btn", width="stretch"):
                _activate(target, f"Switched to session {target}.")


def main() -> None:
    st.set_page_config(
        page_title="AERIS · Mission-state revision",
        layout="wide",
        initial_sidebar_state="auto",
    )
    c.html_block(theme.CSS)
    c.html_block(
        '<div class="aeris-brand">AER<span>I</span>S</div>'
        f'<div class="aeris-purpose">{c.esc(PURPOSE)}</div>'
        f'<div class="aeris-scope">{c.esc(SCOPE)}</div>'
    )
    page = st.radio("aeris-nav", NAV, horizontal=True, label_visibility="collapsed", key="page")

    api = Api()
    try:
        health = api.health()
    except ApiError as err:
        if page == "Research Lab":
            research.render()
            return
        st.error(f"Backend unavailable ({err.kind}): {err.detail}")
        st.markdown(
            "Start it with `scripts/run_app.sh`, then reload. The Research Lab still works offline."
        )
        return

    try:
        sid = _ensure_session(api)
        ctx = api.context(sid)
        state = api.state(sid)
        hist = api.history(sid)
    except ApiError as err:
        st.error(f"Could not load the session ({err.kind}): {err.detail}")
        st.caption(
            "A session saved by an earlier version can fail to replay under the current rules. "
            "It stays stored and unchanged."
        )
        if st.button("Start a new empty mission", key="recover_session_btn"):
            try:
                _activate(api.create_session()["session_id"], "Started a new session.")
            except ApiError as again:
                st.error(f"Could not create a session: {again.detail}")
        return

    interp = health["interpreter"]
    _sidebar(api, sid, interp, bool(ctx.get("strict_salience")), ctx.get("uav_roster"))
    if "fallback" in interp:
        c.note(f"The language model is unavailable, so the rule interpreter is in use: {interp}", warn=True)

    if page == "Mission Control":
        mission_control.render(api, sid, ctx, state, hist)
    elif page == "Mission State":
        mission_state.render(api, sid, state)
    elif page == "Decision Trace":
        decision_trace.render(api, sid, state, hist)
    elif page == "Mission History":
        history.render(api, sid, state, hist)
    else:
        research.render()
