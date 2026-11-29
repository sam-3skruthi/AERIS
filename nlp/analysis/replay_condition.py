# ruff: noqa: E501  (research replay script; long report strings)
"""Replay saved test-split readings under ONE (source tree, validator policy) condition.

No model calls. Uses only ``runner._run_turn`` with an explicit validator, so it also runs against
older source trees (select one with PYTHONPATH). Counts are computed here, not by the evaluation
package. Writes a new directory with predictions, counts, a manifest and a source snapshot.

    PYTHONPATH=<tree>/src .venv/bin/python analysis/replay_condition.py \
        --policy default|recorded --label A_asrun --out <new dir>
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
from missionstate.parsing import ParserError, RuleBasedInterpreter
from missionstate.parsing.structured import parse_turn_semantic
from missionstate.validation import RuleValidator

SPLIT = Path("data/processed/final_v1/splits/test.jsonl")
SYSTEMS = {  # id -> (stored run, uses context, validates)
    "P-LLM": ("experiments/runs_fullsplit/20261125T154024Z_llm_test", True, True),
    "B2": ("experiments/runs_fullsplit/20261125T154025Z_llm_nocontext_test", False, True),
    "P-rules": ("experiments/runs_final/20261123T180135Z_rules_test", True, True),
    "B0": ("experiments/runs_final/20261123T180138Z_rules_nocontext_test", False, True),
    "A1": ("experiments/runs_final/20261123T180140Z_rules_novalidation_test", True, False),
}
COMPARE = ("parsed", "pred_operation", "pred_validation", "pred_transition", "pred_conflicts", "state_match")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Saved:
    name = "saved-readings"

    def __init__(self, rows: dict[str, dict[str, Any]]) -> None:
        self.rows, self.current = rows, ""

    def interpret(self, text: str, turn_id: int, context: object) -> Any:
        row = self.rows[self.current]
        if not row["parsed"]:
            raise ParserError(row["error"] or "stored parser failure")
        return parse_turn_semantic(row["raw_output"], turn_id=turn_id, text=text)


def norm(row: dict[str, Any], key: str) -> Any:
    return sorted(row[key]) if key == "pred_conflicts" else row[key]


def counts(rows: list[dict[str, Any]]) -> dict[str, list[int]]:
    not_applied = [r for r in rows if r["gold_transition"] == "NOT_APPLIED"]
    gold_commit = [r for r in rows if r["gold_transition"] == "COMMITTED"]
    committed = [r for r in rows if r["pred_transition"] == "COMMITTED"]
    return {
        "state_exact": [sum(bool(r["state_match"]) for r in rows), len(rows)],
        "unsafe_commits": [sum(r["pred_transition"] == "COMMITTED" for r in not_applied), len(not_applied)],
        "wrong_commits": [sum(not r["state_match"] for r in committed), len(committed)],
        "false_rejections": [sum(r["pred_transition"] != "COMMITTED" for r in gold_commit), len(gold_commit)],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--policy", required=True, choices=["default", "recorded"])
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    out = a.out / a.label
    out.mkdir(parents=True, exist_ok=False)  # never overwrites a previous run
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
    strict = {d.dialogue_id for d in dialogues if d.scenario.policy.priority_policy == "strict"}
    expected = [ex.example_id for d in dialogues for ex in d.turns]
    summary: dict[str, Any] = {}
    inputs: dict[str, Any] = {}
    for sid, (run_dir, use_context, validate) in SYSTEMS.items():
        path = Path(run_dir) / "predictions.jsonl"
        config = json.loads((Path(run_dir) / "config.json").read_text())
        llm = config.get("llm") or {}
        inputs[sid] = {
            "run": run_dir, "predictions_sha256": sha(path), "run_source": config.get("source"),
            "interpreter": "saved model readings" if llm else "rule grammar (re-executed)",
            "model": llm.get("model"), "model_digest": llm.get("model_digest"),
            "prompt_version": llm.get("prompt_version"), "prompt_sha256": llm.get("prompt_sha256"),
            "seed": (llm.get("inference") or {}).get("seed"),
        }  # fmt: skip
        stored = {r["example_id"]: r for r in map(json.loads, path.read_text().splitlines())}
        interp: Any = Saved(stored) if llm else RuleBasedInterpreter()
        spec = SystemSpec(sid, interp, use_context, validate)
        resolver, rows = ContextResolver(), []
        for d in dialogues:
            ctx = SessionContext(state=_gold_state(d, 0))
            for ex in d.turns:
                if isinstance(interp, Saved):
                    interp.current = ex.example_id
                validator = None
                if validate:
                    validator = validator_for(ex.policy) if a.policy == "recorded" else RuleValidator()
                p, new_ctx = _run_turn(spec, ex, ctx, resolver, validator)
                gold_after = _gold_state(d, ex.gold.state_after_version)
                p.state_match = new_ctx.state == gold_after
                row = asdict(p)
                row["validator_policy"] = (
                    None if not validate else
                    f"recorded:{ex.policy.priority_policy}" if a.policy == "recorded" else "forced:top_only"
                )  # fmt: skip
                rows.append(json.loads(json.dumps(row)))
                ctx = replace(new_ctx, state=gold_after)
        got = [r["example_id"] for r in rows]
        if got != expected or len(set(got)) != len(got):
            raise SystemExit(f"{sid}: missing, duplicated or reordered turns")
        changed = [r["example_id"] for r in rows
                   if any(norm(r, k) != norm(stored[r["example_id"]], k) for k in COMPARE)]  # fmt: skip
        (out / f"{sid}_predictions.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        summary[sid] = {
            "turns": len(rows), "counts": counts(rows), "counts_of_stored_run": counts(list(stored.values())),
            "turns_differing_from_stored": len(changed),
            "differing_in_strict_dialogues": sum(i.split(".")[0] in strict for i in changed),
            "differing_ids": changed,
        }  # fmt: skip
    head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    manifest = {
        "label": a.label, "created_utc": datetime.now(UTC).isoformat(), "model_calls": 0,
        "validator_policy_mode": a.policy, "resolver": "ContextResolver(strict_salience=False)",
        "protocol": "per turn; state resynced to gold; saved readings for model systems",
        "repository_head": head, "source_tree_sha256": tree.hexdigest(),
        "source_snapshot_sha256": sha(out / "source_snapshot.tar.gz"),
        "dataset_version": "mission-dialogue/v2",
        "dataset": {"manifest_sha256": sha(SPLIT.parents[1] / "manifest.json"), "split_sha256": sha(SPLIT)},
        "preprocessing": "none (frozen split read as is)",
        "strict_dialogues": sorted(strict), "script_sha256": sha(Path(__file__)), "inputs": inputs,
    }  # fmt: skip
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    for sid, s in summary.items():
        print(f"{a.label:24} {sid:8}", {k: f"{v[0]}/{v[1]}" for k, v in s["counts"].items()},
              "differs:", s["turns_differing_from_stored"], "in strict:", s["differing_in_strict_dialogues"])  # fmt: skip


if __name__ == "__main__":
    main()
