# ruff: noqa: E501  (research analysis script; long report strings)
"""Run the RULE systems on one split under the current source tree, for code-change comparisons.

Purpose: the deterministic corrections were designed from test-split failures. The development
split was never inspected turn by turn, so running it gives a cleaner estimate of what those
corrections do. Select the source tree with ``PYTHONPATH=<tree>/src`` to compare code versions.

Only the rule interpreter is used: no model readings were ever saved for the development split,
and this script never calls a model. Each turn is validated with its dialogue's RECORDED policy,
so conditions differ only in source code.

This is still the project's own synthetic benchmark with its own gold labels. It is NOT
independent human language and NOT a held-out human evaluation.

    PYTHONPATH=<tree>/src .venv/bin/python analysis/dev_conditions.py --label <name> --out <dir>
"""

import argparse
import hashlib
import json
import subprocess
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
from missionstate.parsing import RuleBasedInterpreter

SYSTEMS = {"P-rules": True, "B0": False}  # id -> uses dialogue context


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def counts(rows: list[dict[str, Any]]) -> dict[str, list[int]]:
    not_applied = [r for r in rows if r["gold_transition"] == "NOT_APPLIED"]
    gold_commit = [r for r in rows if r["gold_transition"] == "COMMITTED"]
    committed = [r for r in rows if r["pred_transition"] == "COMMITTED"]
    return {
        "interpreted": [sum(bool(r["parsed"]) for r in rows), len(rows)],
        "state_exact": [sum(bool(r["state_match"]) for r in rows), len(rows)],
        "unsafe_commits": [
            sum(r["pred_transition"] == "COMMITTED" for r in not_applied), len(not_applied)
        ],
        "wrong_commits": [sum(not r["state_match"] for r in committed), len(committed)],
        "false_rejections": [
            sum(r["pred_transition"] != "COMMITTED" for r in gold_commit), len(gold_commit)
        ],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--split", default="dev", choices=["train", "dev", "test"])
    a = ap.parse_args()
    split = Path(f"data/processed/final_v1/splits/{a.split}.jsonl")
    out = a.out / a.label
    out.mkdir(parents=True, exist_ok=False)  # never overwrites an earlier condition

    package = Path(missionstate.__file__).resolve().parent
    files = sorted(package.rglob("*.py"))
    tree = hashlib.sha256()
    for f in files:
        tree.update(str(f.relative_to(package)).encode())
        tree.update(f.read_bytes())
    with tarfile.open(out / "source_snapshot.tar.gz", "w:gz") as tar:
        for f in files:
            tar.add(f, arcname=f"src/missionstate/{f.relative_to(package)}")

    dialogues = list(read_dialogues(split))
    expected = [ex.example_id for d in dialogues for ex in d.turns]
    summary: dict[str, Any] = {}
    for sid, use_context in SYSTEMS.items():
        spec = SystemSpec(sid, RuleBasedInterpreter(), use_context, True)
        resolver, rows = ContextResolver(), []
        for d in dialogues:
            ctx = SessionContext(state=_gold_state(d, 0))
            for ex in d.turns:
                p, new_ctx = _run_turn(spec, ex, ctx, resolver, validator_for(ex.policy))
                gold_after = _gold_state(d, ex.gold.state_after_version)
                p.state_match = new_ctx.state == gold_after
                row = json.loads(json.dumps(asdict(p)))
                row["validator_policy"] = f"recorded:{ex.policy.priority_policy}"
                rows.append(row)
                ctx = replace(new_ctx, state=gold_after)
        got = [r["example_id"] for r in rows]
        if got != expected or len(set(got)) != len(got):
            raise SystemExit(f"{sid}: missing, duplicated or reordered turns")
        (out / f"{sid}_predictions.jsonl").write_text(
            "".join(json.dumps(r) + "\n" for r in rows)
        )
        summary[sid] = {"turns": len(rows), "counts": counts(rows)}

    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    manifest = {
        "label": a.label,
        "created_utc": datetime.now(UTC).isoformat(),
        "split": a.split,
        "model_calls": 0,
        "interpreter": "RuleBasedInterpreter (re-executed; no saved readings exist for this split)",
        "validator_policy_mode": "recorded per dialogue",
        "resolver": "ContextResolver(strict_salience=False)",
        "protocol": "per turn; state resynced to gold after every turn",
        "repository_head": head,
        "source_tree_sha256": tree.hexdigest(),
        "source_snapshot_sha256": sha(out / "source_snapshot.tar.gz"),
        "dataset_version": "mission-dialogue/v2",
        "dataset": {
            "manifest_sha256": sha(split.parents[1] / "manifest.json"),
            "split_sha256": sha(split),
        },
        "preprocessing": "none (frozen split read as is)",
        "script_sha256": sha(Path(__file__)),
        "caveat": "project's own synthetic benchmark and gold labels; not independent human language",
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    for sid, s in summary.items():
        print(f"{a.label:28} {a.split:5} {sid:8}",
              {k: f"{v[0]}/{v[1]}" for k, v in s["counts"].items()})  # fmt: skip


if __name__ == "__main__":
    main()
