"""Mission History: every instruction, its outcome and the versions it moved between."""

import json
from typing import Any

import streamlit as st

from missionstate.ui.aeris import components as c
from missionstate.ui.aeris import theme
from missionstate.ui.aeris import view_models as vm
from missionstate.ui.aeris.client import Api
from missionstate.ui.aeris.pages.decision_trace import state_after

FILTERS = ["All", "Committed", "Not committed"]


def render(api: Api, sid: str, state: dict[str, Any], history: list[dict[str, Any]]) -> None:
    if not history:
        c.empty("No history yet.")
        return
    committed = sum(r["transition"] == "COMMITTED" for r in history)
    c.stats(
        [
            ("Instructions", len(history)),
            ("Committed", committed),
            ("State unchanged", len(history) - committed),
        ]
    )
    c.note("Loaded from the backend's SQLite store, so it survives application restarts.")
    pick = st.radio("Show", FILTERS, horizontal=True, key="history_filter")
    shown = [
        r for r in history
        if pick == "All" or (r["transition"] == "COMMITTED") == (pick == "Committed")
    ]  # fmt: skip
    cache: dict[int, dict[str, Any]] = {}
    for r in shown[::-1]:
        v = r["version_after"]
        if v not in cache:
            cache[v] = state_after(api, sid, r, state)
        summary = vm.outcome_summary(r, cache[v])
        versions = (
            f"v{r['version_before']} → v{r['version_after']}"
            if r["transition"] == "COMMITTED"
            else f"stayed v{r['version_before']}"
        )
        lines = summary["changes"] or summary["why"]
        c.html_block(
            f'<div class="aeris-card aeris-outcome" style="border-left-color:{theme.KIND_COLOR[summary["kind"]]}">'
            f'<div class="aeris-row"><span>{c.chip(summary["label"], summary["kind"])} <b>Turn {r["turn_id"]}</b> '
            f"“{c.esc(r['utterance'])}”</span><span class='aeris-v aeris-mono'>{c.esc(versions)}</span></div>"
            f"{c.bullet_list(lines)}</div>"
        )
    with st.expander("Table view and export"):
        c.table(vm.history_rows(shown, state))
        st.download_button(
            "Download history (JSON)",
            data=json.dumps(history, indent=2),
            file_name="aeris_history.json",
            mime="application/json",
        )

