"""Page 2 - NLP Command Intelligence: the full pipeline for each command."""

import streamlit as st

from missionstate.ui import backend, components, theme

TITLE = "NLP Command Intelligence"
DESC = "Submit a command and inspect every pipeline stage, the structured request and the state change."


def _scenario_runner() -> None:
    with st.expander("Run a multi-turn example scenario in this session"):
        name = st.selectbox("Scenario", list(components.SCENARIOS), key="nlp_scn")
        st.code("\n".join(components.SCENARIOS[name]), language=None)
        if st.button("Run scenario", key="nlp_run_scn"):
            with st.status("Running scenario through the real pipeline…") as status:
                for line in components.SCENARIOS[name]:
                    rec = backend.submit(line)
                    st.write(f"{backend.STATUS_LABEL[rec.status]} — {line}")
                status.update(label="Scenario finished", state="complete")
            st.rerun()


def _detail(rec) -> None:  # noqa: ANN001
    stt = backend.state()
    components.turn_summary(rec)
    theme.pipeline(components.stage_cards(rec))

    c1, c2, c3 = st.columns(3)
    c1.markdown(theme.metric_card("Operation", rec.operation.value if rec.operation else "—", "requested update"), unsafe_allow_html=True)
    c2.markdown(theme.metric_card("Validation", rec.validation.value if rec.validation else "—", f"transition: {rec.transition.value}"), unsafe_allow_html=True)
    c3.markdown(theme.metric_card("Processing time", f"{rec.latency_ms:.1f} ms", f"interpreter: {rec.interpreter}"), unsafe_allow_html=True)  # fmt: skip

    theme.section("Original command")
    st.markdown(f"<div class='cmd'>{theme.esc(rec.utterance)}</div>", unsafe_allow_html=True)

    a, b = st.columns(2)
    with a:
        theme.section("Parsed intent")
        if rec.interpretation:
            it = rec.interpretation
            st.markdown(f"**{it.intent.value}** → operation **{it.operation.value}**, confidence {it.confidence:.2f}")
            if it.needs_clarification:
                st.warning(f"Interpreter flagged ambiguity: {it.clarification_reason or 'needs clarification'}")
        else:
            st.error(f"No interpretation: {rec.error}")
        theme.section("Extracted entities")
        if rec.interpretation and rec.interpretation.items:
            rows = []
            for i in rec.interpretation.items:
                rows.append({
                    "action": i.action, "target": i.target.text if i.target else None,
                    "reference": i.reference, "priority": i.priority, "constraint": i.constraint,
                    "temporal": i.temporal, "relation": i.relation, "resource": i.resource,
                    "negated": i.negated, "precedence": i.precedence,
                })  # fmt: skip
            st.dataframe(rows, width="stretch", hide_index=True)
        else:
            st.caption("No items extracted.")
    with b:
        theme.section("Resolved references")
        if rec.resolved_ids:
            for rid in rec.resolved_ids:
                st.markdown(f"- `{rid}` → {backend.name_of(stt, rid)}")
        else:
            st.caption("No existing objects were referenced.")
        theme.section("Validation result")
        if rec.conflicts:
            for cf in rec.conflicts:
                theme.banner("err", cf.type.value.replace("_", " ").title(), f"{cf.detail}  (affects: {', '.join(cf.subject_ids) or '—'})")
        elif rec.clarification:
            theme.banner("warn", "Clarification required", rec.clarification)
        elif rec.status.value == "UNSUPPORTED":
            theme.banner("warn", "Unsupported request", rec.message)
        elif rec.status.value in ("NOT_UNDERSTOOD", "ERROR"):
            theme.banner("err" if rec.status.value == "ERROR" else "warn", backend.STATUS_LABEL[rec.status], rec.message)
        else:
            theme.banner("ok", "Valid", "No conflicts detected by the validator.")

    theme.section("Before and after mission state")
    if rec.version_after != rec.version_before:
        try:
            before, after = backend.state_at(rec.version_before), backend.state_at(rec.version_after)
        except IndexError:
            before = after = None
        if before is not None:
            x, y = st.columns(2)
            for col, name, s_ in ((x, f"Before · v{rec.version_before}", before), (y, f"After · v{rec.version_after}", after)):
                with col:
                    st.markdown(f"**{name}**")
                    st.caption(f"{len(s_.tasks)} tasks · {len(s_.constraints)} constraints · {len(s_.spatial_entities)} places · {len(s_.resources)} resources")
                    st.json(backend.dump(s_), expanded=False)
        components.render_diff(rec.diff)
    else:
        st.info(f"State unchanged at v{rec.version_after}. "
                + ("(Nothing was applied.)" if rec.transition.value == "NOT_APPLIED" else ""))  # fmt: skip

    theme.section("Technical details")
    with st.expander("Structured UpdateRequest"):
        if rec.request:
            st.json(backend.dump(rec.request))
        else:
            st.caption("No UpdateRequest was produced for this turn.")
    with st.expander("Raw interpretation (TurnSemantic)"):
        st.json(backend.dump(rec.interpretation) if rec.interpretation else {"error": rec.error})
    with st.expander("Full turn record"):
        st.json(backend.dump(rec))


def render() -> None:
    with st.container(border=True):
        components.command_box("nlp", big=True)
    _scenario_runner()

    hist = backend.history()
    if not hist:
        theme.empty_state("No commands processed yet", "Enter a command above to see each pipeline stage.")
        return
    options = {f"Turn {r.turn_id} · {r.utterance[:60]}": r for r in reversed(hist)}
    default = 0
    last = st.session_state.get("last_turn")
    if last is not None:  # most recent first, which is index 0
        default = 0
    choice = st.selectbox("Inspect turn", list(options), index=default, key="nlp_turn_pick")
    _detail(options[choice])
