"""Reusable interactive components shared by several pages."""

import time
from typing import Any

import plotly.graph_objects as go
import streamlit as st

from missionstate.orchestration import TurnRecord, TurnStatus
from missionstate.schema import MissionState
from missionstate.ui import backend, theme

QUICK_COMMANDS = [
    "Survey Zone A.", "Patrol Zone B.", "Use UAV-1 to survey Zone A.",
    "Do not enter Zone Red.", "Make that the highest priority.", "Cancel the survey.",
]  # fmt: skip
SCENARIOS: dict[str, list[str]] = {
    "ADD → MODIFY with contextual reference": [
        "Survey Zone A.", "Patrol Zone B.", "Make that the highest priority.",
        "Move that one to Zone A.",
    ],
    "Ambiguity → clarification": [
        "Survey Zone A and patrol Zone B.", "Move that one to Zone C.", "The patrol.",
    ],
    "Constraint conflict → rejection": ["Do not enter Zone Red.", "Enter Zone Red."],
    "REMOVE": ["Survey Zone A.", "Patrol Zone B.", "Cancel the survey."],
    "OVERRIDE": ["Do not enter Zone Red.", "Enter Zone Red.", "Override that restriction.",
                 "Enter Zone Red."],  # fmt: skip
    "Unsupported request": ["Deploy the ground robots to Zone A."],
    "UAV assignment + dependency": ["Use UAV-1 to survey Zone A.", "Patrol Zone B after the survey."],
}


def notify(rec: TurnRecord) -> None:
    """Toast with the honest outcome (never 'success' for a rejected/unapplied update)."""
    icon = {"ok": "✅", "info": "➖", "warn": "⚠️", "err": "⛔"}[backend.STATUS_KIND[rec.status]]
    st.toast(f"{backend.STATUS_LABEL[rec.status]}: {rec.message}", icon=icon)


def command_box(prefix: str, *, rows: int = 2, show_quick: bool = True, big: bool = False) -> None:
    """Natural-language input -> the real orchestrator. ``prefix`` keeps widget keys unique."""
    n_key = f"{prefix}_n"
    n = st.session_state.setdefault(n_key, 0)
    key = f"{prefix}_text_{n}"

    def fill(text: str) -> None:
        st.session_state[key] = text

    st.text_area(
        "Operator command", key=key, height=110 if big else 68, label_visibility="collapsed",
        placeholder='Describe or revise the mission, e.g. "Survey Zone A." or "Make that the '
        'highest priority."',
    )  # fmt: skip
    go_col, info_col = st.columns([1, 4])
    run = go_col.button("Process command", type="primary", key=f"{prefix}_go", width="stretch")
    info_col.caption("Runs interpreter → context resolver → validator → state engine "
                     f"({backend.interpreter_name()}).")  # fmt: skip
    if show_quick:
        cols = st.columns(len(QUICK_COMMANDS))
        for i, (c, q) in enumerate(zip(cols, QUICK_COMMANDS, strict=True)):
            c.button(q, key=f"{prefix}_q{i}", on_click=fill, args=(q,), width="stretch")
    if run:
        text = st.session_state.get(key, "").strip()
        if not text:
            st.warning("Enter a command first.")
            return
        with st.status("Processing command…", expanded=False) as status:
            status.update(label="Interpreting → resolving → validating → applying…")
            try:
                rec = backend.submit(text)
            except Exception as err:  # backend bug / provider outage: never crash the page
                status.update(label="Backend error", state="error")
                st.error(f"Backend error: {type(err).__name__}: {err}")
                return
            time.sleep(0.15)
            status.update(
                label=f"{backend.STATUS_LABEL[rec.status]} in {rec.latency_ms:.1f} ms",
                state="error" if rec.status in (TurnStatus.ERROR, TurnStatus.REJECTED_CONFLICT)
                else "complete",
            )  # fmt: skip
        notify(rec)
        st.session_state[n_key] = n + 1  # fresh (empty) input on next render
        st.session_state.nav_after = None
        st.rerun()


def stage_cards(rec: TurnRecord) -> list[tuple[str, str, str, str]]:
    """Six pipeline stages derived strictly from the TurnRecord."""
    it = rec.interpretation
    s1 = ("Natural-language input", rec.utterance, "ok", "1")
    if it is None:
        why = rec.error or "no interpretation produced"
        return [s1, ("Intent recognition", f"failed: {why}", "err", "2"),
                ("Entity extraction", "skipped", "idle", "3"),
                ("Context resolution", "skipped", "idle", "4"),
                ("Validation", "skipped", "idle", "5"),
                ("Mission-state update", "state unchanged", "idle", "6")]  # fmt: skip
    ents = [i.target.text for i in it.items if i.target] + [
        i.resource for i in it.items if i.resource]
    s2 = ("Intent recognition", f"{it.intent.value} · {it.operation.value} · conf {it.confidence:.2f}",
          "warn" if it.needs_clarification else "ok", "2")  # fmt: skip
    s3 = ("Entity extraction", f"{len(it.items)} item(s): " + (", ".join(ents) or "no named entities"),
          "ok", "3")  # fmt: skip
    if rec.request is None:
        return [s1, s2, s3, ("Context resolution", rec.error or "failed", "err", "4"),
                ("Validation", "skipped", "idle", "5"), ("Mission-state update", "state unchanged", "idle", "6")]  # fmt: skip
    res = rec.request.resolution.value
    s4 = ("Context resolution", f"{res} · {len(rec.resolved_ids)} reference(s)",
          "ok" if res == "VALID" else "warn", "4")  # fmt: skip
    v = rec.validation.value if rec.validation else "—"
    s5 = ("Validation", v + (f" · {len(rec.conflicts)} conflict(s)" if rec.conflicts else ""),
          {"VALID": "ok", "INVALID_REQUEST": "err"}.get(v, "warn"), "5")  # fmt: skip
    k6 = {"COMMITTED": "ok", "NO_CHANGE": "info", "NOT_APPLIED": "err" if rec.status is TurnStatus.REJECTED_CONFLICT else "warn"}[rec.transition.value]  # fmt: skip
    s6 = ("Mission-state update", f"{rec.transition.value} · v{rec.version_before} → v{rec.version_after}", k6, "6")  # fmt: skip
    return [s1, s2, s3, s4, s5, s6]


def turn_summary(rec: TurnRecord) -> None:
    """Compact, honest result banner."""
    kind = backend.STATUS_KIND[rec.status]
    theme.banner(kind, f"Turn {rec.turn_id} · {backend.STATUS_LABEL[rec.status]}", rec.message)


def schematic(state: MissionState, height: int = 430) -> go.Figure | None:
    """Schematic (NOT geographic) relation graph: UAVs -> tasks -> zones <- constraints."""
    if not (state.tasks or state.spatial_entities or state.resources or state.constraints):
        return None
    cols: dict[str, list[tuple[str, str, str]]] = {"uav": [], "task": [], "zone": [], "con": []}
    for r in state.resources:
        cols["uav"].append((r.resource_id, f"{r.name}", "#22d3ee"))
    for t in state.tasks:
        c = {"active": "#3b82f6", "completed": "#22c55e", "cancelled": "#64748b"}[t.status.value]
        cols["task"].append((t.task_id, f"{t.task_id} {t.action.value}", c))
    for e in state.spatial_entities:
        cols["zone"].append((e.entity_id, e.name, "#f59e0b"))
    for c_ in state.constraints:
        col = "#ef4444" if c_.status.value == "active" else "#64748b"
        cols["con"].append((c_.constraint_id, f"{c_.constraint_id} {c_.kind.value}", col))
    pos: dict[str, tuple[float, float]] = {}
    nodes: list[tuple[float, float, str, str]] = []
    for xi, key in enumerate(("uav", "task", "zone", "con")):
        items = cols[key]
        for yi, (ident, label, color) in enumerate(items):
            y = (yi + 0.5) / max(len(items), 1)
            pos[ident] = (xi, -y)
            nodes.append((xi, -y, label, color))
    edges: list[tuple[str, str, str]] = []
    edges += [(t.task_id, t.target, "targets") for t in state.tasks if t.target]
    edges += [(c.constraint_id, c.target, "restricts") for c in state.constraints if c.target]
    edges += [(r.resource_id, tid, "assigned") for r in state.resources for tid in r.assigned_task_ids]
    edges += [(d.predecessor_task_id, d.successor_task_id, "before") for d in state.dependencies]
    fig = go.Figure()
    for a, b, _ in edges:
        if a in pos and b in pos:
            fig.add_trace(go.Scatter(x=[pos[a][0], pos[b][0]], y=[pos[a][1], pos[b][1]], mode="lines",
                                     line={"color": "#3a4b70", "width": 1.5}, hoverinfo="skip",
                                     showlegend=False))  # fmt: skip
    fig.add_trace(go.Scatter(
        x=[n[0] for n in nodes], y=[n[1] for n in nodes], mode="markers+text",
        text=[n[2] for n in nodes], textposition="middle right",
        marker={"size": 16, "color": [n[3] for n in nodes], "line": {"width": 1, "color": "#0b1220"}},
        hoverinfo="text", showlegend=False,
    ))  # fmt: skip
    for xi, name in enumerate(("UAVs / resources", "Tasks", "Zones / places", "Constraints")):
        fig.add_annotation(x=xi, y=0.12, text=name, showarrow=False, font={"color": "#8b9bb8", "size": 11})
    fig.update_xaxes(visible=False, range=[-0.3, 3.9])
    fig.update_yaxes(visible=False, range=[-1.05, 0.25])
    return theme.style_fig(fig, height)


def render_diff(diff: Any) -> None:
    if diff is None or diff.is_empty:
        theme.empty_state("No state change", "This command did not modify the mission state.")
        return
    c1, c2, c3 = st.columns(3)
    c1.markdown(f"**Added** ({len(diff.added)})")
    c1.write(list(diff.added) or "—")
    c2.markdown(f"**Removed** ({len(diff.removed)})")
    c2.write(list(diff.removed) or "—")
    c3.markdown(f"**Changed** ({len(diff.changed)})")
    for ch in diff.changed:
        c3.markdown(f"`{ch.object_id}` ({ch.collection})")
        for f in ch.changes:
            c3.caption(f"{f.path}: {f.before!r} → {f.after!r}")
    if diff.objective:
        st.caption(f"objective: {diff.objective.before!r} → {diff.objective.after!r}")
