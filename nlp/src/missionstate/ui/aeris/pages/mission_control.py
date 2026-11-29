"""Mission Control: the landing page. Current mission, command box, latest outcome."""

import hashlib
import uuid
from typing import Any

import streamlit as st

from missionstate.ui.aeris import components as c
from missionstate.ui.aeris import view_models as vm
from missionstate.ui.aeris.client import Api, ApiError

# Suggested instructions only. They are sent through the real pipeline; their outcome depends
# on the current mission state, so no outcome is promised here.
EXAMPLES = [
    "Survey Zone A.",
    "Use UAV-1 to survey Zone B.",
    "Patrol Zone C after the survey.",
    "Make that the highest priority.",
    "Do not enter Zone Red.",
    "Enter Zone Red.",
]


def submit(api: Api, sid: str, text: str, source: str = "text", raw: str | None = None) -> bool:
    """Send one instruction through the real backend. Returns True if the backend answered."""
    if st.session_state.get("busy"):
        return False  # a submission is already in flight; never double-send
    st.session_state["busy"] = True
    # Resending an instruction whose answer was lost reuses its key, so it cannot apply twice.
    request = (sid, text.strip(), source)
    unanswered = st.session_state.get("unanswered")
    key = unanswered[1] if unanswered and unanswered[0] == request else uuid.uuid4().hex
    st.session_state["unanswered"] = (request, key)
    try:
        with st.spinner("Processing: interpretation → resolution → validation → transition…"):
            api.submit(sid, text, source, raw, key)
        st.session_state.pop("unanswered", None)
        st.session_state.pop("last_error", None)
        return True
    except ApiError as err:
        st.session_state["last_error"] = (
            f"No answer was received ({err.kind}): {err.detail}. Sending the same instruction "
            "again from this page will not apply it twice."
        )
        return False
    finally:
        st.session_state["busy"] = False


def render(
    api: Api, sid: str, ctx: dict[str, Any], state: dict[str, Any], history: list[dict[str, Any]]
) -> None:
    active = vm.task_board(state)
    c.stats(
        [
            ("Mission version", f"v{state['state_version']}"),
            ("Active tasks", len(active)),
            ("UAVs / resources", len(state["resources"])),
            ("Active restrictions", sum(k["status"] == "active" for k in state["constraints"])),
        ]
    )
    _command(api, sid, ctx)

    if history:
        c.heading("Latest outcome")
        c.outcome_card(history[-1], state)
        c.empty("Open Decision Trace to see how this decision was reached.")

    _examples(api, sid)
    _voice(api, sid)
    _current_mission(state, active)


def _command(api: Api, sid: str, ctx: dict[str, Any]) -> None:
    c.heading(
        "Give an instruction",
        "Add, change or cancel tasks, assign UAVs, set time windows, or add and override restrictions.",
    )
    if st.session_state.get("last_error"):
        st.error(st.session_state["last_error"])
    if ctx.get("pending_question"):
        c.html_block(
            f'<div class="aeris-banner">{c.chip("Awaiting your answer", "warn")} {c.esc(ctx["pending_question"])}</div>'
        )
    with st.form("composer", clear_on_submit=True):
        text = st.text_input(
            "Operator instruction",
            placeholder="Type an instruction, e.g. “Survey Zone A.”",
            label_visibility="collapsed",
        )
        sent = st.form_submit_button("Send instruction", type="primary")
    if sent:
        if text.strip():
            submit(api, sid, text)
            st.rerun()
        else:
            st.warning("Enter an instruction first.")


def _examples(api: Api, sid: str) -> None:
    c.html_block('<div class="aeris-hint">Examples. Clicking one sends it to this mission.</div>')
    cols = st.columns(3)
    for i, ex in enumerate(EXAMPLES):
        if cols[i % 3].button(ex, key=f"ex_{i}", width="stretch"):
            submit(api, sid, ex)
            st.rerun()


def _current_mission(state: dict[str, Any], active: list[dict[str, Any]]) -> None:
    nm = vm.names(state)
    c.heading("Current mission", f"Mission {state['mission_id']}, version v{state['state_version']}.")
    if not active:
        c.empty("No active tasks yet.")
    c.task_cards(active)

    restrictions = [k for k in state["constraints"] if k["status"] == "active"]
    if restrictions:
        c.heading("Active restrictions")
        c.rows(
            [
                (k["constraint_id"], f"{vm.words(k['kind'])} {nm.get(k['target'], '')}".strip())
                for k in restrictions
            ]
        )
    if state["resources"]:
        c.heading("UAVs and resources")
        c.rows(
            [
                (
                    f"{r['name']} ({vm.words(r['kind'])})",
                    ", ".join(vm.label(i, nm) for i in r["assigned_task_ids"]) or "unassigned",
                )
                for r in state["resources"]
            ]
        )


def _voice(api: Api, sid: str) -> None:
    with st.expander("Voice input (optional, local Whisper; you can edit the text before sending)"):
        gen = st.session_state.get("audio_gen", 0)
        audio = st.audio_input("Record an instruction", key=f"audio_{gen}")
        if audio is not None:
            data = audio.getvalue()
            digest = hashlib.sha256(data).hexdigest()
            if st.session_state.get("audio_hash") != digest:
                st.session_state["audio_hash"] = digest
                st.session_state.pop("voice_error", None)
                try:
                    from missionstate.ui.aeris.speech_cache import transcribe

                    with st.spinner("Transcribing locally…"):
                        text = transcribe(data)
                    st.session_state["transcript"] = text
                    st.session_state["transcript_raw"] = text
                except Exception as err:  # speech is optional: show, never crash the page
                    st.session_state["voice_error"] = f"{type(err).__name__}: {err}"
        if st.session_state.get("voice_error"):
            st.error(f"Voice transcription unavailable. {st.session_state['voice_error']}")
        if "transcript" in st.session_state:
            st.text_area("Transcription (editable)", key="transcript", height=80)
            a, b = st.columns(2)
            if a.button(
                "Submit transcription", key="voice_submit", type="primary", width="stretch"
            ):
                edited = st.session_state.get("transcript", "").strip()
                if edited:
                    raw = st.session_state.get("transcript_raw")
                    submit(api, sid, edited, "voice", raw)
                    for k in ("transcript", "transcript_raw", "audio_hash"):
                        st.session_state.pop(k, None)
                    st.session_state["audio_gen"] = gen + 1
                    st.rerun()
                st.warning("The transcription is empty.")
            if b.button("Discard", key="voice_discard", width="stretch"):
                for k in ("transcript", "transcript_raw", "audio_hash"):
                    st.session_state.pop(k, None)
                st.session_state["audio_gen"] = gen + 1
                st.rerun()
