# ruff: noqa: E501  (research analysis script; long report strings)
"""Replay the saved DEVELOPMENT-split model readings through whichever source tree is on PYTHONPATH.

No model calls. The readings come from a live run made under the ORIGINAL code
(``analysis/dev_llm_run.py``), so replaying them forward through later code versions measures the
deterministic changes on data that was not used to design them — the same method conditions C-G
used on the test split, applied to the development split instead.

Limit of the method, stated plainly: the readings stay fixed. For P-LLM the interpreter sees a
pending question, so a live run under the later code could read some later turns differently. For
B2 the interpreter is given no context at all, so its readings are code-independent and the replay
is exact.

    PYTHONPATH=<tree>/src .venv/bin/python analysis/dev_llm_replay.py \
        --source experiments/runs_phase4_dev_llm --label <name> --out <dir>
"""

import argparse
import hashlib
import json
import tarfile
from dataclasses import asdict, replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import missionstate
from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset import read_dialogues
from missionstate.dataset.generator import validator_for
from missionstate.evaluation.runner import SystemSpec, _gold_state, _run_turn
from missionstate.parsing import ParserError
from missionstate.parsing.structured import parse_turn_semantic

SPLIT = Path("data/processed/final_v1/splits/dev.jsonl")
RUNS = {"P-LLM": ("A_original_PLLM", True), "B2": ("A_original_B2", False)}
COMPARE = ("parsed", "pred_operation", "pred_validation", "pred_transition", "pred_conflicts", "state_match")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Saved:
    name = "saved-dev-readings"

    def __init__(self, rows: dict[str, dict[str, Any]]) -> None:
        self.rows, self.current = rows, ""

    def interpret(self, text: str, turn_id: int, context: object) -> Any:
        row = self.rows[self.current]
        if not row["parsed"]:
            raise ParserError(row["error"] or "stored parser failure")
        return parse_turn_semantic(row["raw_output"], turn_id=turn_id, text=text)


def counts(rows: list[dict[str, Any]]) -> dict[str, list[int]]:
    not_applied = [r for r in rows if r["gold_transition"] == "NOT_APPLIED"]
    gold_commit = [r for r in rows if r["gold_transition"] == "COMMITTED"]
    committed = [r for r in rows if r["pred_transition"] == "COMMITTED"]
    return {
        "interpreted": [sum(bool(r["parsed"]) for r in rows), len(rows)],
        "state_exact": [sum(bool(r["state_match"]) for r in rows), len(rows)],
        "unsafe_commits": [sum(r["pred_transition"] == "COMMITTED" for r in not_applied), len(not_applied)],
        "wrong_commits": [sum(not r["state_match"] for r in committed), len(committed)],
        "false_rejections": [sum(r["pred_transition"] != "COMMITTED" for r in gold_commit), len(gold_commit)],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True, help="directory holding the live dev runs")
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    out = a.out / a.label
    out.mkdir(parents=True, exist_ok=False)

    package = Path(missionstate.__file__).resolve().parent
    files = sorted(package.rglob("*.py"))
    tree = hashlib.sha256()
    for f in files:
        tree.update(str(f.relative_to(package)).encode())
        tree.update(f.read_bytes())
    with tarfile.open(out / "source_snapshot.tar.gz", "w:gz") as tar:
        for f in files:
            tar.add(f, arcname=f"src/missionstate/{f.relative_to(package)}")

    dialogues = list(read_dialogues(SPLIT))
    expected = [ex.example_id for d in dialogues for ex in d.turns]
    summary: dict[str, Any] = {}
    inputs: dict[str, Any] = {}
    for sid, (run_name, use_context) in RUNS.items():
        run_dir = a.source / run_name
        if not (run_dir / "predictions.jsonl").exists():
            print(f"skipping {sid}: no predictions at {run_dir}")
            continue
        status = (run_dir / "STATUS").read_text().strip() if (run_dir / "STATUS").exists() else "?"
        manifest = json.loads((run_dir / "manifest.json").read_text())
        stored = {r["example_id"]: r for r in map(json.loads, (run_dir / "predictions.jsonl").read_text().splitlines())}
        inputs[sid] = {
            "run": str(run_dir), "status": status, "turns_available": len(stored),
            "predictions_sha256": sha(run_dir / "predictions.jsonl"),
            "model": manifest["llm"]["model"], "model_digest": manifest["llm"]["model_digest"],
            "prompt_version": manifest["llm"]["prompt_version"],
            "prompt_sha256": manifest["llm"]["prompt_sha256"],
            "seed": manifest["llm"]["inference"]["seed"],
            "source_tree_of_live_run": manifest["source_tree_sha256"],
        }
        if status != "COMPLETE":
            print(f"WARNING {sid}: live run is {status}; replaying the {len(stored)} turns written so far")

        interp = Saved(stored)
        spec = SystemSpec(sid, interp, use_context, True)
        resolver, rows = ContextResolver(), []
        for d in dialogues:
            if not all(ex.example_id in stored for ex in d.turns):
                continue  # only whole dialogues: a partial dialogue has no meaningful context
            ctx = SessionContext(state=_gold_state(d, 0))
            for ex in d.turns:
                interp.current = ex.example_id
                p, new_ctx = _run_turn(spec, ex, ctx, resolver, validator_for(ex.policy))
                gold_after = _gold_state(d, ex.gold.state_after_version)
                p.state_match = new_ctx.state == gold_after
                row = json.loads(json.dumps(asdict(p)))
                row.setdefault("validator_policy", f"recorded:{ex.policy.priority_policy}")
                rows.append(row)
                ctx = replace(new_ctx, state=gold_after)
        done = [r["example_id"] for r in rows]
        if len(set(done)) != len(done):
            raise SystemExit(f"{sid}: duplicated turns")
        changed = [
            r["example_id"] for r in rows
            if any((sorted(r[k]) if k == "pred_conflicts" else r[k])
                   != (sorted(stored[r["example_id"]][k]) if k == "pred_conflicts" else stored[r["example_id"]][k])
                   for k in COMPARE)
        ]  # fmt: skip
        (out / f"{sid}_predictions.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        summary[sid] = {
            "turns_replayed": len(rows),
            "whole_split": len(rows) == len(expected),
            "counts": counts(rows),
            "counts_of_live_run_restricted_to_same_turns": counts(
                [stored[i] for i in done]
            ),
            "turns_differing_from_live_run": len(changed),
            "differing_ids": changed,
        }
    manifest_out = {
        "label": a.label, "created_utc": datetime.now(UTC).isoformat(), "model_calls": 0,
        "split": "dev", "validator_policy_mode": "recorded per dialogue",
        "resolver": "ContextResolver(strict_salience=False)",
        "source_tree_sha256": tree.hexdigest(),
        "source_snapshot_sha256": sha(out / "source_snapshot.tar.gz"),
        "dataset": {"split_sha256": sha(SPLIT)},
        "script_sha256": sha(Path(__file__)),
        "inputs": inputs,
        "caveat": "DEVELOPMENT data, project's own synthetic gold; readings fixed from the original-code run",
    }
    (out / "manifest.json").write_text(json.dumps(manifest_out, indent=2))
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    for sid, s in summary.items():
        print(f"{a.label:26} {sid:7} n={s['turns_replayed']:5} whole_split={s['whole_split']}",
              {k: f"{v[0]}/{v[1]}" for k, v in s["counts"].items()},
              "| differs from live:", s["turns_differing_from_live_run"])  # fmt: skip


if __name__ == "__main__":
    main()
