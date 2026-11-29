"""AERIS view models: pure functions over real orchestrator output (no Streamlit)."""

import json

from missionstate.orchestration import MissionOrchestrator
from missionstate.parsing import RuleBasedInterpreter
from missionstate.ui.aeris import research_data as rd
from missionstate.ui.aeris import view_models as vm


def run(*texts: str) -> tuple[dict, list[dict]]:  # type: ignore[type-arg]
    o = MissionOrchestrator(RuleBasedInterpreter(), strict_salience=True)
    sid = o.create_session().session_id
    for t in texts:
        o.submit(sid, t)
    state = json.loads(o.state(sid).model_dump_json())
    hist = [json.loads(r.model_dump_json()) for r in o.history(sid)]
    return state, hist


def stages_of(rec: dict) -> dict[str, dict[str, str]]:  # type: ignore[type-arg]
    return {s["name"]: s for s in vm.pipeline_stages(rec)}


def test_committed_turn_stages_and_diff() -> None:
    _, hist = run("Survey Zone A.")
    st = stages_of(hist[0])
    assert [st[k]["kind"] for k in st] == ["ok"] * 5
    assert (
        st["State transition"]["headline"] == "COMMITTED"
        and st["State transition"]["detail"] == "v0 → v1"
    )
    assert "+ added T-1" in vm.diff_lines(hist[0]["diff"])


def test_conflict_turn_shows_validation_and_transition_separately() -> None:
    _, hist = run("Do not enter Zone Red.", "Enter Zone Red.")
    st = stages_of(hist[1])
    assert st["Deterministic validation"]["headline"] == "INVALID_REQUEST"
    assert (
        st["Conflict analysis"]["headline"] == "1 conflict(s)"
        and "constraint_conflict" in st["Conflict analysis"]["detail"]
    )
    assert (
        st["State transition"]["headline"] == "NOT_APPLIED"
        and st["State transition"]["kind"] == "muted"
    )


def test_clarification_and_unsupported_skip_validation() -> None:
    _, hist = run(
        "Survey Zone A and patrol Zone B.",
        "Move that one to Zone C.",
        "Deploy the ground robots to Zone A.",
    )
    amb = stages_of(hist[1])
    assert amb["Context resolution"]["headline"] == "Clarification required"
    assert amb["Deterministic validation"]["headline"] == "Skipped"
    assert amb["Conflict analysis"]["headline"] == "1 conflict(s)"  # the reference_conflict
    uns = stages_of(hist[2])
    assert uns["Context resolution"]["headline"] == "Unsupported concept"
    assert uns["State transition"]["headline"] == "NOT_APPLIED"


def test_unparseable_turn_is_not_interpreted() -> None:
    _, hist = run("banana")
    st = stages_of(hist[0])
    assert (
        st["Interpretation"]["kind"] == "err"
        and st["Context resolution"]["headline"] == "Not reached"
    )


def test_names_rows_and_history_rows() -> None:
    state, hist = run("Use UAV-1 to survey Zone A.", "Patrol Zone B after the survey.")
    nm = vm.names(state)
    assert nm["Z-A"] == "Zone A" and nm["T-1"].startswith("survey")
    assert vm.resource_rows(state)[0]["assigned tasks"].startswith("T-1")
    rows = vm.history_rows(hist, state)
    assert rows[1]["version"] == "v1 → v2" and rows[0]["source"] == "text"
    assert vm.task_rows(state)[0]["target"] == "Zone A"


def test_item_fields_hide_empty_and_format_mentions() -> None:
    _, hist = run("Survey Zone A.")
    fields = dict(vm.item_fields(hist[0]["interpretation"]["items"][0]))
    assert fields["target"] == "Zone A [zone] (declared new place)" and "role" not in fields


def test_research_loader_classifies_by_location(tmp_path) -> None:  # type: ignore[no-untyped-def]
    for loc, with_metrics in (("runs", True), ("runs_final", False), ("superseded", True)):
        d = tmp_path / loc / "r1"
        d.mkdir(parents=True)
        (d / "config.json").write_text(
            json.dumps(
                {
                    "system": "P-LLM",
                    "system_id": "llm",
                    "turns": 283,
                    "dialogues": 48,
                    "per_family_subset": "3",
                }
            )
        )
        if with_metrics:
            (d / "metrics.json").write_text(json.dumps({"mission_state_exact_match": 0.5}))
    runs = {r["location"]: r for r in rd.load_runs(tmp_path)}
    assert (
        runs["runs"]["class"].startswith("HISTORICAL") and runs["runs"]["source"] == "unavailable"
    )
    assert (
        runs["runs_final"]["class"].startswith("INCOMPLETE")
        and runs["runs_final"]["metrics"] is None
    )
    assert runs["superseded"]["class"].startswith("SUPERSEDED")
    assert rd.headline(runs["runs"]["metrics"])["state exact"] == 0.5 and rd.headline(None) == {}
