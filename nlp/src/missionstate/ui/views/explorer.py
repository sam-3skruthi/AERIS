"""Page 3 - Mission State Explorer (read-only views of the real state; edits go via commands)."""

import streamlit as st

from missionstate.schema import MissionState
from missionstate.ui import backend, components, theme

TITLE = "Mission State Explorer"
DESC = "Browse tasks, UAVs, places, constraints and dependencies, and inspect any version."


def _table(rows: list[dict], key: str, ident: str) -> dict | None:
    """Selectable table; returns the selected row (dict) or None."""
    if not rows:
        theme.empty_state("Nothing here yet", "Issue a command to populate this view.")
        return None
    ev = st.dataframe(rows, width="stretch", hide_index=True, on_select="rerun",
                      selection_mode="single-row", key=key)  # fmt: skip
    sel = ev.selection.rows if ev and ev.selection else []
    return rows[sel[0]] if sel else None


def _match(row: dict, q: str) -> bool:
    return not q or q.lower() in " ".join(str(v) for v in row.values()).lower()


def _detail(title: str, obj: object, extra: dict[str, object]) -> None:
    with st.container(border=True):
        st.markdown(f"**{title}**")
        a, b = st.columns(2)
        a.json(backend.dump(obj))
        with b:
            for k, v in extra.items():
                st.markdown(f"**{k}**")
                st.write(v if v else "—")


def _tabs(stt: MissionState, q: str, show_all: bool) -> None:
    ents = {e.entity_id: e for e in stt.spatial_entities}
    tasks_by_id = {t.task_id: t for t in stt.tasks}
    tabs = st.tabs([f"Tasks ({len(stt.tasks)})", f"UAVs & resources ({len(stt.resources)})",
                    f"Locations ({len(stt.spatial_entities)})", f"Constraints ({len(stt.constraints)})",
                    f"Dependencies ({len(stt.dependencies)})", f"Time windows ({len(stt.temporal_constraints)})",
                    "Metadata"])  # fmt: skip

    with tabs[0]:
        status = st.multiselect("Status", ["active", "completed", "cancelled"],
                                default=["active", "completed", "cancelled"] if show_all else ["active", "completed"], key="ex_tstat")  # fmt: skip
        rows = [{"id": t.task_id, "action": t.action.value, "target": backend.name_of(stt, t.target),
                 "priority": t.priority, "status": t.status.value, "role": t.role.value,
                 "assigned UAVs": ", ".join(r.name for r in stt.resources if t.task_id in r.assigned_task_ids)}
                for t in stt.tasks if t.status.value in status]  # fmt: skip
        sel = _table([r for r in rows if _match(r, q)], "ex_tasks", "id")
        if sel:
            t = tasks_by_id[sel["id"]]
            _detail(f"Task {t.task_id}", t, {
                "Depends on (predecessors)": [d.predecessor_task_id for d in stt.dependencies if d.successor_task_id == t.task_id],
                "Blocks (successors)": [d.successor_task_id for d in stt.dependencies if d.predecessor_task_id == t.task_id],
                "Time windows": [w.model_dump(mode="json", exclude_none=True) for w in stt.temporal_constraints if w.subject_id == t.task_id],
                "Assigned resources": [r.resource_id for r in stt.resources if t.task_id in r.assigned_task_ids],
            })  # fmt: skip
    with tabs[1]:
        kinds = sorted({r.kind.value for r in stt.resources})
        kf = st.multiselect("Kind", kinds, default=kinds, key="ex_rk")
        rows = [{"id": r.resource_id, "name": r.name, "kind": r.kind.value,
                 "capabilities": ", ".join(r.capabilities), "assigned tasks": ", ".join(r.assigned_task_ids)}
                for r in stt.resources if r.kind.value in kf]  # fmt: skip
        sel = _table([r for r in rows if _match(r, q)], "ex_res", "id")
        if sel:
            r = next(x for x in stt.resources if x.resource_id == sel["id"])
            _detail(f"Resource {r.resource_id}", r, {"Assigned tasks": [f"{tid} ({tasks_by_id[tid].action.value})" for tid in r.assigned_task_ids]})  # fmt: skip
        st.caption("Resources are operator-stated; automatic allocation is a later project phase.")
    with tabs[2]:
        rows = [{"id": e.entity_id, "name": e.name, "kind": e.kind.value, "aliases": ", ".join(e.aliases)} for e in stt.spatial_entities]
        sel = _table([r for r in rows if _match(r, q)], "ex_ent", "id")
        if sel:
            e = ents[sel["id"]]
            _detail(f"{e.kind.value.title()} {e.name}", e, {
                "Tasks targeting it": [f"{t.task_id} ({t.action.value}, {t.status.value})" for t in stt.tasks if t.target == e.entity_id],
                "Constraints on it": [f"{c.constraint_id} ({c.kind.value}, {c.status.value})" for c in stt.constraints if c.target == e.entity_id],
                "Relations": [f"{backend.name_of(stt, r.subject_id)} {r.relation.value} {backend.name_of(stt, r.object_id)}" for r in stt.spatial_relations if e.entity_id in (r.subject_id, r.object_id)],
            })  # fmt: skip
        st.caption("Locations are symbolic named places; the contract carries no coordinates.")
    with tabs[3]:
        status = st.multiselect("Status", ["active", "overridden", "cancelled"], default=["active", "overridden"], key="ex_cstat")
        rows = [{"id": c.constraint_id, "kind": c.kind.value, "target": backend.name_of(stt, c.target), "status": c.status.value,
                 "parameters": str(c.parameters) if c.parameters else ""} for c in stt.constraints if c.status.value in status]  # fmt: skip
        sel = _table([r for r in rows if _match(r, q)], "ex_con", "id")
        if sel:
            c = next(x for x in stt.constraints if x.constraint_id == sel["id"])
            _detail(f"Constraint {c.constraint_id}", c, {"Time windows": [w.model_dump(mode="json", exclude_none=True) for w in stt.temporal_constraints if w.subject_id == c.constraint_id]})  # fmt: skip
    with tabs[4]:
        rows = [{"id": d.dependency_id, "predecessor": d.predecessor_task_id, "successor": d.successor_task_id,
                 "meaning": f"{tasks_by_id[d.successor_task_id].action.value} after {tasks_by_id[d.predecessor_task_id].action.value}"}
                for d in stt.dependencies]  # fmt: skip
        _table([r for r in rows if _match(r, q)], "ex_dep", "id")
    with tabs[5]:
        rows = [{"id": w.temporal_id, "subject": w.subject_id, **w.model_dump(mode="json", exclude={"temporal_id", "subject_id"}, exclude_none=True)} for w in stt.temporal_constraints]  # fmt: skip
        _table([r for r in rows if _match(r, q)], "ex_tw", "id")
    with tabs[6]:
        a, b = st.columns(2)
        a.markdown(f"**Mission id** `{stt.mission_id}`  \n**Schema** `{stt.schema_version}`  \n**State version** {stt.state_version}  \n**Objective** {stt.objective or '—'}")  # fmt: skip
        b.json(backend.dump(stt.metadata))
        with st.expander("Raw mission-state/v1 JSON"):
            st.json(backend.dump(stt))


def render() -> None:
    s = backend.session()
    cur = s.state.state_version
    top = st.columns([2, 2, 1])
    q = top[0].text_input("Search entities", placeholder="id, name, action, status…", key="ex_q")
    ver = top[1].slider("State version", 0, max(cur, 1), cur, key="ex_ver", disabled=cur == 0,
                        help="Every committed update creates an immutable version.")  # fmt: skip
    show_all = top[2].toggle("Show cancelled", value=True, key="ex_all")
    if cur == 0:
        theme.empty_state("Mission is empty (v0)", "Use the command box below, e.g. “Survey Zone A.”")
        stt = s.state
    else:
        stt = backend.state_at(ver)
        if ver != cur:
            theme.banner("info", f"Viewing historical version v{ver}", f"Current version is v{cur}. This view is read-only.")
    _tabs(stt, q, show_all)

    theme.section("State-change history")
    committed = [r for r in backend.history() if r.diff is not None and not r.diff.is_empty]
    if not committed:
        st.caption("No committed changes yet.")
    for r in reversed(committed):
        with st.expander(f"v{r.version_before} → v{r.version_after} · {r.utterance}"):
            st.caption(r.message)
            components.render_diff(r.diff)

    theme.section("Modify the mission")
    st.caption("The backend exposes no direct field editing, so there are no edit forms. Every change "
               "goes through the validated pipeline via a natural-language command:")  # fmt: skip
    with st.container(border=True):
        components.command_box("ex", show_quick=False)
