"""Page 4 - Conflict Detection & Validation."""

import plotly.graph_objects as go
import streamlit as st

from missionstate.orchestration import TurnStatus
from missionstate.schema import MissionState
from missionstate.ui import backend, components, theme

TITLE = "Conflict Detection & Validation"
DESC = "Validator verdicts, conflict explanations, pending clarifications and accepted/rejected updates."

DISPOSITION = {
    TurnStatus.COMMITTED: ("Accepted", "ok"), TurnStatus.NO_CHANGE: ("Accepted (no change)", "info"),
    TurnStatus.REJECTED_CONFLICT: ("Rejected", "err"), TurnStatus.NEEDS_CLARIFICATION: ("Unresolved", "warn"),
    TurnStatus.UNSUPPORTED: ("Rejected (unsupported)", "warn"), TurnStatus.NOT_UNDERSTOOD: ("Not understood", "warn"),
    TurnStatus.ERROR: ("Error", "err"),
}  # fmt: skip


def render() -> None:
    s = backend.session()
    hist = backend.history()
    cnt = backend.counts(hist)
    pend = s.context.pending
    conflicts = [(r, c) for r in hist for c in r.conflicts]

    # Contract integrity: re-validate the live state against mission-state/v1 invariants.
    try:
        MissionState.model_validate(s.state.model_dump())
        integrity = ("Valid", "ok", "mission-state/v1 invariants hold")
    except Exception as err:  # pragma: no cover - would indicate an engine bug
        integrity = ("VIOLATED", "err", str(err)[:80])

    if not hist:
        theme.banner("info", "No commands validated yet", "Submit commands to see validator verdicts here.")
    elif pend:
        theme.banner("warn", "Clarification pending", pend.question)
    else:
        last = hist[-1]
        theme.banner(backend.STATUS_KIND[last.status], f"Latest command: {backend.STATUS_LABEL[last.status]}", last.message)

    theme.metric_row([
        ("Current state", integrity[0], integrity[2], integrity[1]),
        ("Conflicts detected", len(conflicts), "across all turns", "err" if conflicts else "ok"),
        ("Rejected turns", cnt.get("REJECTED_CONFLICT", 0) + cnt.get("UNSUPPORTED", 0), "state left unchanged", "err" if cnt.get("REJECTED_CONFLICT") else "ok"),
        ("Needs clarification", cnt.get("NEEDS_CLARIFICATION", 0), "1 open now" if pend else "none open", "warn" if pend else "ok"),
        ("Accepted turns", cnt.get("COMMITTED", 0) + cnt.get("NO_CHANGE", 0), "applied by the state engine", "ok"),
    ])  # fmt: skip

    if pend:
        theme.section("Open clarification")
        with st.container(border=True):
            st.markdown(f"**{pend.question}**")
            st.caption(f"Ambiguous expression: “{pend.expression}” · candidates: "
                       + ", ".join(backend.name_of(s.state, c) for c in pend.candidates))  # fmt: skip
            st.caption("Answer in the box; the answer is resolved by the pipeline against this question.")
            components.command_box("val", show_quick=False)

    c1, c2 = st.columns([2, 3])
    with c1:
        theme.section("Conflict categories")
        if not conflicts:
            theme.empty_state("No conflicts recorded", "Conflict types appear here once the validator rejects an update.")
        else:
            from collections import Counter
            n = Counter(c.type.value for _, c in conflicts)
            fig = go.Figure(go.Bar(x=list(n.values()), y=[k.replace("_", " ") for k in n], orientation="h", marker_color="#ef4444"))
            st.plotly_chart(theme.style_fig(fig, 260), width="stretch", key="val_cats")
    with c2:
        theme.section("Conflict explanations")
        if not conflicts:
            st.caption("—")
        for r, c in reversed(conflicts):
            with st.container(border=True):
                st.markdown(theme.badge(c.type.value.replace("_", " "), "err") + f" &nbsp; turn {r.turn_id}", unsafe_allow_html=True)
                st.markdown(f"“{r.utterance}”")
                st.write(c.detail)
                st.caption("Affected entities: " + (", ".join(backend.name_of(s.state, i) for i in c.subject_ids) or "—"))
                if c.type.value == "constraint_conflict":
                    st.caption("Supported resolution: explicitly override the restriction (e.g. “Override that restriction.”), then re-issue the command.")  # fmt: skip
                else:
                    st.caption("No automatic resolution is offered by the backend; revise the command.")

    theme.section("Turn dispositions")
    if not hist:
        theme.empty_state("No turns yet")
    else:
        st.dataframe([{"turn": r.turn_id, "command": r.utterance, "disposition": DISPOSITION[r.status][0],
                       "validation": r.validation.value if r.validation else "—", "conflicts": ", ".join(c.type.value for c in r.conflicts),
                       "version": f"v{r.version_before}→v{r.version_after}", "explanation": r.message} for r in reversed(hist)],
                     width="stretch", hide_index=True)  # fmt: skip
