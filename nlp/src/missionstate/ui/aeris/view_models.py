"""Pure functions turning backend JSON (state, TurnRecord) into display structures. No Streamlit.

Everything shown by the UI about a decision comes from these functions applied to real backend
responses; nothing is inferred beyond what the record contains.
"""

from typing import Any

# ok = committed; warn = clarification; err = rejected/invalid; muted = no change.
STATUS_KIND = {
    "COMMITTED": "ok", "NO_CHANGE": "muted", "NEEDS_CLARIFICATION": "warn",
    "REJECTED_CONFLICT": "err", "UNSUPPORTED": "err", "NOT_UNDERSTOOD": "err", "ERROR": "err",
}  # fmt: skip
STATUS_LABEL = {
    "COMMITTED": "Committed", "NO_CHANGE": "No change", "NEEDS_CLARIFICATION": "Needs clarification",
    "REJECTED_CONFLICT": "Rejected (conflict)", "UNSUPPORTED": "Rejected (unsupported)",
    "NOT_UNDERSTOOD": "Rejected (not understood)", "ERROR": "Internal error",
}  # fmt: skip
# Must not nudge an operator who said "don't ..." into sending the positive instruction.
RESTATE = (
    "Send one short instruction that states what you actually want. To forbid a place, say "
    "“Do not enter” followed by its name. If you wanted nothing to change, you do not need to "
    "send anything."
)
HEADLINE = {
    "COMMITTED": "The mission was updated.",
    "NO_CHANGE": "Nothing needed to change.",
    "NEEDS_CLARIFICATION": "AERIS needs one more detail before it can act.",
    "REJECTED_CONFLICT": "Rejected: it conflicts with the current mission.",
    "UNSUPPORTED": "Rejected: AERIS cannot represent this request.",
    "NOT_UNDERSTOOD": "Rejected: AERIS could not safely interpret this.",
    "ERROR": "An internal error occurred.",
}
CONFLICT_PLAIN = {
    "task_conflict": "Two tasks would clash with each other.",
    "constraint_conflict": "It collides with an active restriction.",
    "priority_conflict": "The requested priorities are inconsistent.",
    "temporal_conflict": "The time windows are inconsistent.",
    "spatial_conflict": "The places or spatial relations are inconsistent.",
    "dependency_conflict": "The task ordering would be inconsistent.",
    "resource_conflict": "A UAV or sensor would be used inconsistently.",
    "reference_conflict": "AERIS cannot tell which object you mean.",
}
VALIDATION_KIND = {
    "VALID": "ok", "NEEDS_CLARIFICATION": "warn", "UNSUPPORTED_REQUEST": "warn", "INVALID_REQUEST": "err",
}  # fmt: skip
TRANSITION_KIND = {"COMMITTED": "ok", "NO_CHANGE": "info", "NOT_APPLIED": "muted"}


def names(state: dict[str, Any]) -> dict[str, str]:
    """id -> human label for entities, resources, tasks and constraints."""
    out: dict[str, str] = {e["entity_id"]: e["name"] for e in state["spatial_entities"]}
    out.update({r["resource_id"]: r["name"] for r in state["resources"]})
    for t in state["tasks"]:
        tgt = out.get(t["target"], t["target"]) if t["target"] else "-"
        out[t["task_id"]] = f"{t['action']} {tgt}"
    for c in state["constraints"]:
        tgt = out.get(c["target"], c["target"]) if c["target"] else "-"
        out[c["constraint_id"]] = f"{c['kind']} {tgt}"
    return out


def label(ident: str, nm: dict[str, str]) -> str:
    return f"{ident} · {nm[ident]}" if ident in nm else ident


def task_rows(state: dict[str, Any]) -> list[dict[str, Any]]:
    nm = names(state)
    return [
        {"id": t["task_id"], "action": t["action"], "target": nm.get(t["target"], t["target"]),
         "priority": t["priority"], "role": t["role"], "status": t["status"],
         "parameters": t["parameters"] or ""}
        for t in state["tasks"]
    ]  # fmt: skip


def resource_rows(state: dict[str, Any]) -> list[dict[str, Any]]:
    nm = names(state)
    return [
        {"id": r["resource_id"], "name": r["name"], "kind": r["kind"],
         "capabilities": ", ".join(r["capabilities"]),
         "assigned tasks": ", ".join(label(i, nm) for i in r["assigned_task_ids"])}
        for r in state["resources"]
    ]  # fmt: skip


def constraint_rows(state: dict[str, Any]) -> list[dict[str, Any]]:
    nm = names(state)
    return [
        {"id": c["constraint_id"], "kind": c["kind"], "target": nm.get(c["target"], c["target"] or "-"),
         "status": c["status"], "parameters": c["parameters"] or ""}
        for c in state["constraints"]
    ]  # fmt: skip


def entity_rows(state: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"id": e["entity_id"], "name": e["name"], "kind": e["kind"], "aliases": ", ".join(e["aliases"])}
        for e in state["spatial_entities"]
    ]  # fmt: skip


def item_fields(item: dict[str, Any]) -> list[tuple[str, str]]:
    """Non-empty fields of one raw interpretation item, in a stable display order."""
    order = ["action", "target", "reference", "role", "priority", "constraint", "temporal",
             "relation", "related", "resource", "negated", "precedence", "extra"]  # fmt: skip
    out: list[tuple[str, str]] = []
    for k in order:
        v = item.get(k)
        if v in (None, False, "", {}, []):
            continue
        if isinstance(v, dict) and "text" in v:
            decl = " (declared new place)" if v.get("declared") else ""
            hint = f" [{v['kind_hint']}]" if v.get("kind_hint") else ""
            v = f"{v['text']}{hint}{decl}"
        out.append((k, str(v)))
    return out


def diff_lines(diff: dict[str, Any] | None) -> list[str]:
    if not diff:
        return []
    lines = [f"+ added {i}" for i in diff.get("added", [])]
    lines += [f"- removed {i}" for i in diff.get("removed", [])]
    for ch in diff.get("changed", []):
        for f in ch["changes"]:
            lines.append(
                f"~ {ch['object_id']} ({ch['collection']}): {f['path']}: {f['before']} → {f['after']}"
            )
    if diff.get("objective"):
        o = diff["objective"]
        lines.append(f"~ objective: {o['before']} → {o['after']}")
    return lines


def pipeline_stages(rec: dict[str, Any]) -> list[dict[str, str]]:
    """The five backend stages of one turn, each with the status the backend actually reported."""
    req = rec.get("request")
    interp = rec.get("interpretation")
    stages: list[dict[str, str]] = []

    if interp is None:
        stages.append({"name": "Interpretation", "kind": "err", "headline": "Not interpreted",
                       "detail": rec.get("error") or "no interpretation produced"})  # fmt: skip
    else:
        note = rec.get("error")
        stages.append({
            "name": "Interpretation", "kind": "warn" if note else "ok",
            "headline": f'{interp["operation"]} · {interp["intent"]}',
            "detail": f'confidence {interp["confidence"]}' + (f" · {note}" if note else ""),
        })  # fmt: skip

    if req is None:
        stages.append(
            {"name": "Context resolution", "kind": "muted", "headline": "Not reached", "detail": ""}
        )
        resolved_ok = False
    else:
        res = req["resolution"]
        if res == "VALID":
            ids = ", ".join(rec.get("resolved_ids") or []) or "no existing objects referenced"
            stages.append({"name": "Context resolution", "kind": "ok",
                           "headline": "Grounded to canonical request", "detail": ids})  # fmt: skip
        elif res == "NEEDS_CLARIFICATION":
            stages.append({"name": "Context resolution", "kind": "warn", "headline": "Clarification required",
                           "detail": req.get("clarification") or ""})  # fmt: skip
        else:
            stages.append({"name": "Context resolution", "kind": "warn", "headline": "Unsupported concept",
                           "detail": ", ".join(req.get("unsupported_concepts") or [])})  # fmt: skip
        resolved_ok = res == "VALID"

    if not resolved_ok:
        stages.append({"name": "Deterministic validation", "kind": "muted", "headline": "Skipped",
                       "detail": "no valid request to validate"})  # fmt: skip
    else:
        v = rec.get("validation") or "?"
        stages.append({"name": "Deterministic validation", "kind": VALIDATION_KIND.get(v, "muted"),
                       "headline": v, "detail": f'operation {rec.get("operation")}'})  # fmt: skip

    conflicts = rec.get("conflicts") or []
    if conflicts:
        stages.append({"name": "Conflict analysis", "kind": "err" if rec.get("validation") == "INVALID_REQUEST" else "warn",
                       "headline": f"{len(conflicts)} conflict(s)",
                       "detail": "; ".join(sorted({c["type"] for c in conflicts}))})  # fmt: skip
    elif resolved_ok:
        stages.append(
            {"name": "Conflict analysis", "kind": "ok", "headline": "No conflicts", "detail": ""}
        )
    else:
        stages.append(
            {"name": "Conflict analysis", "kind": "muted", "headline": "Not reached", "detail": ""}
        )

    tr = rec.get("transition", "NOT_APPLIED")
    vb, va = rec["version_before"], rec["version_after"]
    stages.append({"name": "State transition", "kind": TRANSITION_KIND.get(tr, "muted"), "headline": tr,
                   "detail": f"v{vb} → v{va}" if tr == "COMMITTED" else f"state unchanged at v{vb}"})  # fmt: skip
    return stages


def history_rows(history: list[dict[str, Any]], state: dict[str, Any]) -> list[dict[str, Any]]:
    nm = names(state)
    return [
        {
            "turn": r["turn_id"], "time (UTC)": r["timestamp"][:19].replace("T", " "),
            "source": r["input_source"], "instruction": r["utterance"],
            "operation": r["operation"] or "-", "target": ", ".join(label(i, nm) if i in nm else f"{i} (proposed, not in state)" for i in r["resolved_ids"]) or "-",
            "validation": r["validation"] or "-", "transition": r["transition"],
            "version": f'v{r["version_before"]} → v{r["version_after"]}', "status": r["status"],
        }
        for r in history
    ]  # fmt: skip


# --- plain-language layer ------------------------------------------------------------------
# Built only from the backend's state and TurnRecord; nothing is inferred beyond them.


def words(value: object) -> str:
    """"avoid_zone" -> "avoid zone"."""
    return str(value).replace("_", " ")


def _by_id(state: dict[str, Any]) -> dict[str, tuple[str, dict[str, Any]]]:
    out: dict[str, tuple[str, dict[str, Any]]] = {}
    for coll, key in (
        ("tasks", "task_id"), ("constraints", "constraint_id"), ("spatial_entities", "entity_id"),
        ("resources", "resource_id"), ("temporal_constraints", "temporal_id"),
        ("dependencies", "dependency_id"),
    ):  # fmt: skip
        for obj in state.get(coll, []):
            out[obj[key]] = (coll, obj)
    return out


def _task_phrase(ident: str, state: dict[str, Any]) -> str:
    nm = names(state)
    return f"{ident} ({words(nm[ident])})" if ident in nm else ident


def window_phrase(w: dict[str, Any]) -> str:
    parts = []
    if w.get("absolute_start"):
        parts.append(f"from {w['absolute_start']}")
    if w.get("absolute_end"):
        parts.append(f"until {w['absolute_end']}")
    if w.get("start_s") is not None:
        parts.append(f"starting at t+{w['start_s']} s")
    if w.get("end_s") is not None:
        parts.append(f"ending at t+{w['end_s']} s")
    if w.get("duration_s") is not None:
        parts.append(f"for {w['duration_s']} s")
    return " ".join(parts)


def describe_added(ident: str, state: dict[str, Any]) -> str:
    nm = names(state)
    found = _by_id(state).get(ident)
    if found is None:
        if ident.startswith("relation:"):
            _, subject, relation, obj = ident.split(":", 3)
            return f"New relation: {nm.get(subject, subject)} {words(relation)} {nm.get(obj, obj)}"
        return f"Added {ident}"
    coll, o = found
    if coll == "tasks":
        role = " as backup" if o["role"] == "backup" else ""
        prio = f", priority {o['priority']}" if o["priority"] else ""
        return f"New task {ident}: {words(o['action'])} {nm.get(o['target'], o['target'] or '')}{role}{prio}"
    if coll == "constraints":
        return f"New restriction {ident}: {words(o['kind'])} {nm.get(o['target'], o['target'] or '')}".rstrip()
    if coll == "spatial_entities":
        return f"New place: {o['name']} ({o['kind']})"
    if coll == "resources":
        tasks = ", ".join(_task_phrase(i, state) for i in o["assigned_task_ids"]) or "no task"
        kind = "UAV" if o["kind"] == "uav" else words(o["kind"])
        return f"New {kind} {o['name']}, assigned to {tasks}"
    if coll == "temporal_constraints":
        return f"New time window on {_task_phrase(o['subject_id'], state)}: {window_phrase(o)}"
    return (
        f"New ordering: {_task_phrase(o['successor_task_id'], state)} starts after "
        f"{_task_phrase(o['predecessor_task_id'], state)}"
    )


def _shown(value: object, nm: dict[str, str]) -> str:
    if value in (None, "", [], {}):
        return "none"
    return words(nm.get(value, value) if isinstance(value, str) else value)


def change_sentences(diff: dict[str, Any] | None, state: dict[str, Any]) -> list[str]:
    """One readable sentence per change in a StateDiff. ``state`` is the state after the turn."""
    if not diff:
        return []
    nm = names(state)
    out = [describe_added(i, state) for i in diff.get("added", [])]
    out += [f"Removed {i}" for i in diff.get("removed", [])]
    for ch in diff.get("changed", []):
        who = _task_phrase(ch["object_id"], state)
        for f in ch["changes"]:
            path, before, after = f["path"], f["before"], f["after"]
            if path == "status" and after == "cancelled":
                out.append(f"Cancelled {who}")
            elif path == "status" and after == "overridden":
                out.append(f"Lifted (overrode) restriction {who}")
            else:
                out.append(
                    f"{who}: {words(path)} changed from {_shown(before, nm)} to {_shown(after, nm)}"
                )
    if diff.get("objective"):
        o = diff["objective"]
        out.append(f"Objective changed from {o['before']} to {o['after']}")
    return out


def outcome_summary(rec: dict[str, Any], state: dict[str, Any]) -> dict[str, Any]:
    """What happened, why, and whether the mission state changed."""
    status = rec["status"]
    vb, va = rec["version_before"], rec["version_after"]
    changed = rec["transition"] == "COMMITTED"
    why: list[str] = []
    next_step = ""
    if status == "COMMITTED":
        why.append("The instruction was interpreted, every reference was resolved, and no validation rule was violated.")
    elif status == "NO_CHANGE":
        why.append("The request was valid but asked for no effective change (for example an acknowledgement).")
    elif status == "NEEDS_CLARIFICATION":
        why.append(rec.get("clarification") or rec["message"])
        next_step = "Answer the question in the command box, or type a new instruction."
    elif status == "REJECTED_CONFLICT":
        for cf in rec["conflicts"]:
            plain = CONFLICT_PLAIN.get(cf["type"], words(cf["type"]))
            why.append(f"{plain} {cf['detail']} [{cf['type']}]")
        next_step = "Revise the instruction, or explicitly override the restriction if that is what you intend."
    elif status == "UNSUPPORTED":
        concepts = (rec.get("request") or {}).get("unsupported_concepts") or []
        why.append(
            "Outside the supported mission vocabulary: " + ", ".join(concepts)
            if concepts else rec["message"]
        )
        next_step = RESTATE
    else:
        why.append(rec["message"])
        next_step = RESTATE
    if status != "COMMITTED" and rec.get("error") and status in ("NOT_UNDERSTOOD", "ERROR"):
        why.append(f"Technical reason: {rec['error']}")
    return {
        "status": status,
        "kind": STATUS_KIND.get(status, "muted"),
        "label": STATUS_LABEL.get(status, status),
        "headline": HEADLINE.get(status, status),
        "state_line": (
            f"Mission state changed: version v{vb} → v{va}."
            if changed else f"Mission state did not change. It remains at version v{vb}."
        ),
        "why": why,
        "changes": change_sentences(rec.get("diff"), state) if changed else [],
        "next_step": next_step,
    }


def task_board(state: dict[str, Any], *, status: str = "active") -> list[dict[str, Any]]:
    """Each task with its assigned UAVs, restrictions on its target, timing and ordering."""
    nm = names(state)
    board = []
    for t in state["tasks"]:
        if t["status"] != status:
            continue
        tid = t["task_id"]
        board.append({
            "id": tid,
            "title": f"{words(t['action']).capitalize()} {nm.get(t['target'], t['target'] or '')}".strip(),
            "priority": t["priority"],
            "role": t["role"],
            "uavs": [r["name"] for r in state["resources"] if tid in r["assigned_task_ids"]],
            "restrictions": [
                f"{c['constraint_id']}: {words(c['kind'])} {nm.get(c['target'], c['target'] or '')}".rstrip()
                for c in state["constraints"]
                if c["status"] == "active" and c["target"] and c["target"] == t["target"]
            ],
            "timing": [
                window_phrase(w) for w in state["temporal_constraints"] if w["subject_id"] == tid
            ],
            "after": [
                _task_phrase(d["predecessor_task_id"], state)
                for d in state["dependencies"] if d["successor_task_id"] == tid
            ],
        })  # fmt: skip
    return sorted(board, key=lambda b: (b["priority"] is None, b["priority"] or 0, b["id"]))
