"""Mission State: the structured state, readable without JSON; raw JSON stays available."""

import json
from typing import Any

import streamlit as st

from missionstate.ui.aeris import components as c
from missionstate.ui.aeris import view_models as vm
from missionstate.ui.aeris.client import Api, ApiError


def render(api: Api, sid: str, state: dict[str, Any]) -> None:
    current = state["state_version"]
    ver = current
    if current > 0:
        ver = st.select_slider(
            "State version",
            options=list(range(current + 1)),
            value=current,
            key="state_version_pick",
        )
    shown = state
    if ver != current:
        try:
            shown = api.state(sid, ver)
        except ApiError as err:
            st.error(f"Could not load version {ver}: {err.detail}")
            return
        c.note(f"Showing historical version v{ver}. The current mission is v{current}.", warn=True)

    nm = vm.names(shown)
    c.heading(f"Tasks (version v{shown['state_version']})")
    active = vm.task_board(shown)
    if not active:
        c.empty("No active tasks.")
    c.task_cards(active)
    inactive = [r for r in vm.task_rows(shown) if r["status"] != "active"]
    if inactive:
        c.heading("Cancelled or completed tasks", "Kept for audit; they are never reactivated.")
        c.table(inactive)

    c.heading("UAVs and resources", "Declared by the operator. There is no allocation, battery or position data.")
    c.table(vm.resource_rows(shown))
    c.heading("Restrictions", "Overridden restrictions stay listed so that overrides remain visible.")
    c.table(vm.constraint_rows(shown))
    c.heading("Places", "Symbolic names only. There are no coordinates, so no map is drawn.")
    c.table(vm.entity_rows(shown))

    if shown["temporal_constraints"]:
        c.heading("Time windows")
        c.table(
            [
                {"id": w["temporal_id"], "applies to": vm.label(w["subject_id"], nm),
                 "window": vm.window_phrase(w)}
                for w in shown["temporal_constraints"]
            ]
        )  # fmt: skip
    if shown["dependencies"]:
        c.heading("Task ordering")
        c.table(
            [
                {"id": d["dependency_id"], "first": vm.label(d["predecessor_task_id"], nm),
                 "then": vm.label(d["successor_task_id"], nm)}
                for d in shown["dependencies"]
            ]
        )  # fmt: skip
    if shown["spatial_relations"]:
        c.heading("Spatial relations")
        c.table(
            [
                {"subject": nm.get(r["subject_id"], r["subject_id"]),
                 "relation": vm.words(r["relation"]),
                 "object": nm.get(r["object_id"], r["object_id"])}
                for r in shown["spatial_relations"]
            ]
        )  # fmt: skip

    with st.expander("Advanced: raw mission-state/v1 JSON"):
        st.json(shown, expanded=False)
        st.download_button(
            "Download this state (JSON)",
            data=json.dumps(shown, indent=2),
            file_name=f"{shown['mission_id']}_v{shown['state_version']}.json",
            mime="application/json",
        )
