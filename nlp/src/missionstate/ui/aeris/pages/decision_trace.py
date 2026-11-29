"""Decision Trace: how one instruction was processed, stage by stage, from the saved TurnRecord."""

from typing import Any

import streamlit as st

from missionstate.ui.aeris import components as c
from missionstate.ui.aeris import view_models as vm
from missionstate.ui.aeris.client import Api, ApiError


def state_after(api: Api, sid: str, rec: dict[str, Any], fallback: dict[str, Any]) -> dict[str, Any]:
    """The state as it was right after this turn, so old turns are described correctly."""
    if rec["version_after"] == fallback["state_version"]:
        return fallback
    try:
        return api.state(sid, rec["version_after"])
    except ApiError:
        return fallback


def render(api: Api, sid: str, state: dict[str, Any], history: list[dict[str, Any]]) -> None:
    if not history:
        c.empty("Nothing to trace yet. Send an instruction from Mission Control.")
        return
    by_id = {r["turn_id"]: r for r in history}
    pick = st.selectbox(
        "Instruction",
        list(by_id)[::-1],
        format_func=lambda i: f"Turn {i}: {by_id[i]['utterance']}",
        key="trace_turn",
    )
    render_trace(by_id[pick], state_after(api, sid, by_id[pick], state))


def render_trace(rec: dict[str, Any], state: dict[str, Any]) -> None:
    c.outcome_card(rec, state)
    nm = vm.names(state)
    stages = vm.pipeline_stages(rec)
    c.heading(
        "How the decision was made",
        "The interpreter only proposes a reading. Resolution, validation and the state change are deterministic.",
    )
    for number, stage in enumerate(stages, 1):
        c.html_block(
            f'<div class="aeris-step"><div class="n">{number}</div><div><div><b>{c.esc(stage["name"])}</b> '
            f"{c.chip(stage['headline'], stage['kind'])}</div>"
            f'<div class="aeris-muted">{c.esc(stage["detail"])}</div></div></div>'
        )

    interp = rec.get("interpretation")
    c.heading("What AERIS read in your words")
    if interp is None:
        c.note("No interpretation was produced.", warn=True)
    elif not interp["items"]:
        c.empty("No actionable items (an acknowledgement or a request for clarification).")
    else:
        for i, item in enumerate(interp["items"], 1):
            c.html_block(f'<div class="aeris-hint">Item {i}</div>')
            c.rows(vm.item_fields(item))

    c.heading("References")
    bindings = rec.get("reference_bindings") or []
    if bindings:
        c.rows([(f"\u201c{expression}\u201d", vm.label(ident, nm)) for expression, ident in bindings])
    else:
        c.empty("This instruction referred to nothing by name or pronoun.")
    others = [
        i for i in rec["resolved_ids"] if i not in {ident for _, ident in bindings}
    ]
    if others:
        c.rows([("Other objects involved", ", ".join(vm.label(i, nm) for i in others))])

    if rec["conflicts"]:
        c.heading("Conflicts")
        for cf in rec["conflicts"]:
            subjects = ", ".join(
                vm.label(i, nm) if i in nm else f"{i} (proposed, not applied)"
                for i in cf["subject_ids"]
            )
            c.html_block(
                f'<div class="aeris-warn"><b>{c.esc(vm.CONFLICT_PLAIN.get(cf["type"], cf["type"]))}</b><br>'
                f"{c.esc(cf['detail'])}<br><span class='aeris-muted'>{c.esc(cf['type'])} · {c.esc(subjects or 'no subject ids')}</span></div>"
            )

    with st.expander("Technical details"):
        c.rows(
            [
                ("Interpreter", rec["interpreter"]),
                ("Operation", rec["operation"] or "-"),
                ("Validation outcome", rec["validation"] or "not reached"),
                ("Transition outcome", rec["transition"]),
                ("Interpreter confidence", interp["confidence"] if interp else "-"),
                ("Latency", f"{rec['latency_ms']} ms"),
                ("Input source", rec["input_source"]),
                ("Raw transcript", rec["raw_transcript"] or "-"),
                ("Pipeline note", rec["error"] or "-"),
            ]
        )
        lines = vm.diff_lines(rec.get("diff"))
        if lines:
            st.code("\n".join(lines), language="diff")
        st.json(rec, expanded=False)
