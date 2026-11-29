"""Read-only loaders for experiment outputs and dataset facts shown in Research & Evaluation.

Every run is classified by *where it lives and what provenance it carries*; nothing is recomputed
or re-labelled as fresh. Missing outputs are shown as incomplete, never filled in.
"""

import hashlib
import json
import os
from pathlib import Path
from typing import Any

LOCATIONS = {
    "runs": "HISTORICAL (pre-fix code, no recorded source revision)",
    "runs_postfix": "POST-FIX rule run (no recorded source revision)",
    "runs_final": "FINAL (source revision recorded by the run)",
    "runs_fullsplit": "FINAL full test split (source revision recorded by the run)",
    "runs_b1": "B1 BASELINE (283-turn subset)",
    "runs_b1_feasibility": "B1 FEASIBILITY PROBE (dev split, not a result)",
    "runs_b1probe": "B1 PROBE (not a result)",
    "runs_negationfix": "POST-NEGATION-FIX run (new evaluation, not part of the paper's results)",
    "runs_phase2": "PHASE-2 run (recorded validator policy; not held out)",
    "superseded": "SUPERSEDED (kept for transparency; not used)",
}


def root() -> Path:
    env = os.environ.get("MISSIONSTATE_ROOT")
    return Path(env) if env else Path(__file__).resolve().parents[4]


def _read(path: Path) -> Any | None:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def _scope(cfg: dict[str, Any]) -> str:
    sub = cfg.get("per_family_subset")
    kind = (
        "whole test split" if sub in (None, "whole split", 0) else f"{sub} dialogues/family subset"
    )
    return f"{cfg.get('dialogues', '?')} dialogues · {cfg.get('turns', '?')} turns ({kind})"


def _source(cfg: dict[str, Any]) -> str:
    src = cfg.get("source")
    if not src:
        return "unavailable"
    commit = (src.get("git_commit") or "")[:10]
    dirty = " (DIRTY tree)" if src.get("git_dirty_in_src_scripts") else ""
    return f"git {commit}{dirty} · src sha256 {str(src.get('src_tree_sha256', ''))[:10]}"


def load_runs(base: Path | None = None) -> list[dict[str, Any]]:
    base = base or root() / "experiments"
    out: list[dict[str, Any]] = []
    locs = dict(LOCATIONS)
    if (
        base.is_dir()
    ):  # any additional runs_final* folder (e.g. sensitivity reruns) is a FINAL-class folder
        for extra in sorted(
            p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("runs_final")
        ):
            locs.setdefault(extra, LOCATIONS["runs_final"])
    for loc, cls in locs.items():
        d = base / loc
        if not d.is_dir():
            continue
        for run in sorted(d.iterdir()):
            if not run.is_dir() or (run / "summary.json").exists():
                continue  # a post-hoc replay summary is not an evaluation run
            cfg = _read(run / "config.json")
            met = _read(run / "metrics.json")
            llm = (cfg or {}).get("llm") or {}
            row: dict[str, Any] = {
                "run": run.name,
                "location": loc,
                "class": cls,
                "complete": met is not None,
                "system": (cfg or {}).get("system_id") or (cfg or {}).get("system", "?"),
                "label": (cfg or {}).get("system", "?"),
                "scope": _scope(cfg) if cfg else "unknown (no config.json)",
                "turns": (cfg or {}).get("turns"),
                "model": llm.get("model") or "n/a (rule interpreter)",
                "prompt": llm.get("prompt_version")
                or ("v1 (inferred; not recorded)" if llm else "n/a"),
                "source": _source(cfg or {}),
                "wall_s": (cfg or {}).get("wall_clock_s"),
                "started_utc": (cfg or {}).get("started_utc", ""),
                "metrics": met,
            }
            if met is None:
                row["class"] = "INCOMPLETE / IN PROGRESS (no outputs written yet)"
            out.append(row)
    return out


def headline(m: dict[str, Any] | None) -> dict[str, Any]:
    if not m:
        return {}

    def g(prefix: str) -> Any:
        return next((v for k, v in m.items() if k.startswith(prefix)), None)

    return {
        "interpreted": g("structured_output_validity"), "operation acc": g("operation_accuracy"),
        "outcome acc": g("validation_outcome_accuracy"), "state exact": g("mission_state_exact_match"),
        "unsafe commit rate": g("unsafe_commit_rate"), "wrong commit rate": g("wrong_commit_rate"),
        "false rejection rate": g("false_rejection_rate"),
    }  # fmt: skip


COMPARISON_METRICS = (
    ("Mission state exact match (higher is better)", "mission_state_exact_match"),
    ("Reference resolution accuracy (higher is better)", "reference_resolution_accuracy"),
    ("Validation outcome accuracy (higher is better)", "validation_outcome_accuracy"),
    ("Unsafe commit rate (lower is better)", "unsafe_commit_rate"),
    ("Wrong commit rate (lower is better)", "wrong_commit_rate"),
    ("False rejection rate (lower is better)", "false_rejection_rate"),
    ("Conflict detection macro F1 (higher is better)", "conflict_detection_macro_f1"),
)


def comparison_rows(runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per metric, one column per run, with the stored values unchanged."""
    out = []
    for title, prefix in COMPARISON_METRICS:
        row: dict[str, Any] = {"metric": title}
        for r in sorted(runs, key=lambda x: str(x["label"]), reverse=True):
            value = next(
                (v for k, v in (r["metrics"] or {}).items() if k.startswith(prefix)), "-"
            )
            row[r["label"]] = str(value)
        out.append(row)
    return out


def paired_safety(base: Path | None = None) -> list[dict[str, Any]]:
    """Stored paired unsafe-commit analysis, as-run and post-hoc policy-corrected, kept apart."""
    data = _read((base or root()) / "analysis" / "out" / "paired_safety.json")
    out: list[dict[str, Any]] = []
    for key, label in (("as_run", "as run"), ("policy_corrected", "policy-corrected (post-hoc)")):
        s = ((data or {}).get(key) or {}).get("safety")
        if s:
            out.append(
                {"analysis": label,
                 "P-LLM unsafe": f"{s['p_unsafe']} / {s['n_gold_not_applied']}",
                 "B2 unsafe": f"{s['b2_unsafe']} / {s['n_gold_not_applied']}",
                 "exact McNemar p": f"{s['mcnemar_exact_p']:.3g}"}
            )  # fmt: skip
    return out


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def dataset_info(base: Path | None = None) -> dict[str, Any]:
    d = (base or root()) / "data" / "processed" / "final_v1"
    man = _read(d / "manifest.json")
    if man is None:
        return {"available": False}
    files = [
        "manifest.json",
        "dialogues.jsonl",
        "splits/train.jsonl",
        "splits/dev.jsonl",
        "splits/test.jsonl",
    ]
    return {
        "available": True, "version": man.get("dataset_version"), "generator": man.get("generator_version"),
        "seed": man.get("master_seed"), "dialogues": man.get("dialogues"), "turns": man.get("turns"),
        "splits": man.get("split_counts"), "hard_sets": man.get("hard_set_counts"),
        "hashes": {f: sha256(d / f) for f in files if (d / f).exists()},
    }  # fmt: skip
