"""Page 1 - Mission Control (all figures come from the live session)."""

import plotly.graph_objects as go
import streamlit as st

from missionstate.ui import backend, components, theme

TITLE = "Mission Control"
DESC = "Live mission overview and direct natural-language command entry."


def render() -> None:
    s = backend.session()
    stt = s.state
    hist = backend.history()
    cnt = backend.counts(hist)
    tasks_active = sum(t.status.value == "active" for t in stt.tasks)
    uavs = [r for r in stt.resources if r.kind.value == "uav"]
    pending = 1 if s.context.pending else 0
    conflicts = sum(len(r.conflicts) for r in hist)
    label, kind = backend.mission_status(s)

    theme.metric_row([
        ("Mission status", label, f"session {s.session_id}", kind),
        ("Tasks", len(stt.tasks), f"{tasks_active} active", ""),
        ("UAVs declared", len(uavs), "operator-stated resources", ""),
        ("Pending commands", pending, "open clarification" if pending else "none", "warn" if pending else "ok"),
        ("Validation conflicts", conflicts, f"{cnt.get('REJECTED_CONFLICT', 0)} rejected turn(s)", "err" if conflicts else "ok"),
        ("State version", f"v{stt.state_version}", f"{len(hist)} turn(s) processed", ""),
    ])  # fmt: skip

    theme.section("Command entry")
    with st.container(border=True):
        components.command_box("mc")
    last = st.session_state.get("last_turn")
    if last is not None:
        components.turn_summary(last)
        c1, c2 = st.columns([1, 5])
        if c1.button("Inspect pipeline →", key="mc_inspect"):
            st.session_state.page = "NLP Command Intelligence"
            st.rerun()

    left, right = st.columns([3, 2])
    with left:
        theme.section("Mission overview — schematic")
        fig = components.schematic(stt)
        if fig is None:
            theme.empty_state("Nothing to visualise yet", "Submit a command to create tasks, zones or UAVs.")
        else:
            st.plotly_chart(fig, width="stretch", key="mc_schematic")
            st.caption("Schematic of symbolic relations only. The mission state holds named "
                       "zones, not coordinates, so no map is shown.")  # fmt: skip
    with right:
        theme.section("Recent commands")
        if not hist:
            theme.empty_state("No commands yet")
        for r in reversed(hist[-6:]):
            k = backend.STATUS_KIND[r.status]
            st.markdown(f"{theme.badge(backend.STATUS_LABEL[r.status], k)} &nbsp;"
                        f"<span class='cmd'>{theme.esc(r.utterance)}</span>", unsafe_allow_html=True)  # fmt: skip

    c1, c2 = st.columns(2)
    with c1:
        theme.section("Recent mission-state changes")
        changes = [r for r in hist if r.diff is not None and not r.diff.is_empty]
        if not changes:
            theme.empty_state("No state changes yet")
        for r in reversed(changes[-5:]):
            st.markdown(f"**v{r.version_before} → v{r.version_after}** · {theme.esc(r.utterance)}",
                        unsafe_allow_html=True)  # fmt: skip
            st.caption(r.message)
    with c2:
        theme.section("Mission activity timeline")
        if not hist:
            theme.empty_state("No activity yet")
        else:
            col = {"ok": "#22c55e", "info": "#22d3ee", "warn": "#f59e0b", "err": "#ef4444"}
            fig2 = go.Figure(go.Scatter(
                x=[r.turn_id for r in hist], y=[r.version_after for r in hist], mode="lines+markers",
                line={"shape": "hv", "color": "#3b82f6"},
                marker={"size": 11, "color": [col[backend.STATUS_KIND[r.status]] for r in hist]},
                text=[f"{r.utterance}<br>{backend.STATUS_LABEL[r.status]}<br>{r.timestamp:%H:%M:%S} UTC" for r in hist],
                hoverinfo="text",
            ))  # fmt: skip
            fig2.update_xaxes(title="turn", dtick=1)
            fig2.update_yaxes(title="state version", dtick=1)
            st.plotly_chart(theme.style_fig(fig2, 280), width="stretch", key="mc_timeline")
            st.caption("Marker colour: green committed · cyan no change · amber clarification/unsupported · red rejected.")
