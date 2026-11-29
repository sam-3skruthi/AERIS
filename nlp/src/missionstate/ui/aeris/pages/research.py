"""Research Lab: saved experiment outputs with their provenance, and what is still not done."""

from typing import Any

import streamlit as st

from missionstate.ui.aeris import components as c
from missionstate.ui.aeris import research_data as rd


@st.cache_data(show_spinner="Reading experiment outputs…", ttl=30)
def _runs() -> list[dict]:  # type: ignore[type-arg]
    return rd.load_runs()


@st.cache_data(show_spinner="Hashing dataset files…")
def _dataset() -> dict:  # type: ignore[type-arg]
    return rd.dataset_info()


def _run_table(runs: list[dict[str, Any]]) -> None:
    table = []
    for r in runs:
        h = rd.headline(r["metrics"])
        table.append({
            "run": r["run"], "class": r["class"], "system": r["label"], "scope": r["scope"],
            "model": r["model"], "prompt": r["prompt"], "source revision": r["source"],
            **{k: ("-" if v is None else str(v)) for k, v in h.items()},
        })  # fmt: skip
    c.table(table)


def render() -> None:
    c.note(
        "Everything here is read from saved files. These are historical results of past runs, "
        "not fresh model output. They describe the code as it was when each run was made.",
        warn=True,
    )
    c.note(
        "Gold labels come from this project's own resolver, validator and engine. Agreement with "
        "gold is internal consistency on a synthetic benchmark, not independent correctness.",
        warn=True,
    )
    c.note(
        "Runs outside the POST-NEGATION-FIX and PHASE-2 classes predate the code corrections and "
        "include those defects. The later runs were made after failing test cases had been read, "
        "so they are not held-out results.",
        warn=True,
    )
    runs = _runs()
    t_head, t_runs, t_data, t_status = st.tabs(
        ["Key results", "All experiment runs", "Benchmark", "Done vs not done"]
    )
    with t_head:
        full = [r for r in runs if r["location"] == "runs_fullsplit" and r["complete"]]
        c.heading("Full test split: P-LLM (with context) vs B2 (no context)", "As run.")
        c.table(rd.comparison_rows(full))
        paired = rd.paired_safety()
        if paired:
            c.heading(
                "Unsafe commits on the same turns",
                "Unsafe = committed although gold says the state must not change. Both rows are "
                "post-hoc analyses; the corrected row never replaces the as-run row.",
            )
            c.table(paired)
            c.note(
                "The evaluation runner always used the default validator policy, although some "
                "dialogues record a strict policy. The 'policy-corrected' row replays the saved "
                "model outputs with the recorded policy."
            )
        b1 = [r for r in runs if r["location"] == "runs_b1" and r["complete"]]
        if b1:
            c.heading(
                "B1 whole-state baseline (283-turn subset)",
                "A weak baseline: its exact-state score is below the score of copying the input state "
                "unchanged (60/283), so beating it is not strong evidence for AERIS.",
            )
            c.table(
                [
                    {"run": r["run"], "turns": r["turns"],
                     "state exact": r["metrics"].get("mission_state_exact_match"),
                     "contract-valid states": r["metrics"].get("contract_valid_states")}
                    for r in b1
                ]
            )  # fmt: skip
    with t_runs:
        if not runs:
            c.empty("No experiment folders found.")
        classes = sorted({r["class"] for r in runs})
        pick = st.multiselect("Provenance class", classes, default=classes)
        shown = [r for r in runs if r["class"] in pick]
        _run_table(shown)
        c.note(
            "Scopes differ and must not be compared directly: some runs cover a 283-turn subset, "
            "others the full 1,569-turn test split."
        )
        pending = [r for r in runs if not r["complete"]]
        if pending:
            c.note(
                f"{len(pending)} run folder(s) have no metrics (aborted or incomplete). They are "
                "listed as incomplete and no values are shown.",
                warn=True,
            )
        with st.expander("Raw metrics of one run"):
            done = [r for r in shown if r["complete"]]
            if done:
                sel = st.selectbox(
                    "Run", [f"{r['location']}/{r['run']}" for r in done], key="raw_run"
                )
                st.json(
                    next(r for r in done if f"{r['location']}/{r['run']}" == sel)["metrics"],
                    expanded=False,
                )
    with t_data:
        info = _dataset()
        if not info["available"]:
            c.empty("Dataset manifest not found.")
        else:
            c.rows([("Dataset version", info["version"]), ("Kind", "synthetic, template-generated"),
                    ("Generator", info["generator"]), ("Master seed", info["seed"]),
                    ("Dialogues / turns", f'{info["dialogues"]} / {info["turns"]}'),
                    ("Split (dialogues)", info["splits"])])  # fmt: skip
            c.heading("SHA-256 of frozen files (final_v1)")
            c.rows(list(info["hashes"].items()), mono_values=True)
            c.heading("Hard subsets (turn counts)")
            c.rows(list((info["hard_sets"] or {}).items()))
    with t_status:
        c.heading("Completed and verifiable")
        c.rows(
            [
                ("Synthetic benchmark", "generated, frozen, replay-checked"),
                ("P-LLM and B2 full test split", "run; metrics recompute from saved predictions"),
                ("B1 whole-state baseline", "run on the 283-turn subset only"),
                ("Validator-policy defect in the evaluation runner",
                 "fixed; earlier runs keep their as-run values"),
            ]
        )
        c.heading("Not done")
        c.rows(
            [
                ("Human audit of benchmark labels", "PENDING: no annotations collected"),
                ("150-turn human-authored challenge set", "PLANNED: not collected"),
                ("Full evaluation of the negation fix with the language model", "NOT RUN"),
                ("Evaluation of the corrections on unseen human wording", "NOT RUN"),
            ]
        )
        c.note(
            "The validator ablation is a harness sanity check only: removing a validator can only "
            "add commits, and the gold conflict labels come from the same validator."
        )
