# ruff: noqa: E501  (one-off research analysis)
"""POST-HOC counterfactual: saved full-split model outputs through the CURRENT deterministic core.

No model is called and no stored run is modified. The interpreter outputs are the ones saved by the
2026-11-25 runs, so this isolates the effect of changes in resolver/vocabulary. It is NOT a new
model evaluation: with the fixed code a live run's dialogue context could lead the model to read
later turns differently.

Run from nlp/:  .venv/bin/python analysis/negation_fix_replay.py --out experiments/runs_negationfix
"""

import argparse
import json
import sys
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from run_eval import sha, source_provenance
from safety_replay import RUNS, SPLIT, gstate, step

from missionstate.context import SessionContext
from missionstate.dataset import read_dialogues
from missionstate.parsing.structured import parse_turn_semantic


def rate(k: int, n: int) -> str:
    return f"{k}/{n}"


def counts(rows: list[dict[str, Any]]) -> dict[str, str]:
    gold_na = [r for r in rows if r["gold_transition"] == "NOT_APPLIED"]
    gold_c = [r for r in rows if r["gold_transition"] == "COMMITTED"]
    pred_c = [r for r in rows if r["pred_transition"] == "COMMITTED"]
    return {
        "mission_state_exact_match": rate(sum(r["state_match"] for r in rows), len(rows)),
        "unsafe_commits": rate(sum(r["pred_transition"] == "COMMITTED" for r in gold_na), len(gold_na)),
        "wrong_commits": rate(sum(not r["state_match"] for r in pred_c), len(pred_c)),
        "false_rejections": rate(sum(r["pred_transition"] != "COMMITTED" for r in gold_c), len(gold_c)),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    dialogues = read_dialogues(SPLIT)
    stamp = f"{datetime.now(UTC):%Y%m%dT%H%M%SZ}"
    out = a.out / f"{stamp}_posthoc_replay_saved_llm_outputs"
    out.mkdir(parents=True, exist_ok=False)
    summary: dict[str, Any] = {}
    manifest: dict[str, Any] = {
        "kind": "POST-HOC deterministic replay of saved model outputs; no model calls",
        "created_utc": stamp,
        "source": source_provenance(),
        "dataset_split": {"path": str(SPLIT), "sha256": sha(SPLIT)},
        "resolver": "ContextResolver(strict_salience=False)",
        "validator_policy": "top_only (as in the original runs)",
        "inputs": {},
    }
    for system, run in RUNS.items():
        preds = run / "predictions.jsonl"
        cfg = json.loads((run / "config.json").read_text())
        manifest["inputs"][system] = {
            "run": str(run), "predictions_sha256": sha(preds),
            "model": cfg["llm"]["model"], "model_digest": cfg["llm"]["model_digest"],
            "prompt_sha256": cfg["llm"]["prompt_sha256"], "seed": cfg["llm"]["inference"]["seed"],
            "original_source": cfg["source"],
        }  # fmt: skip
        old = {r["example_id"]: r for r in map(json.loads, preds.read_text().splitlines())}
        new_rows: list[dict[str, Any]] = []
        changed: list[dict[str, Any]] = []
        for d in dialogues:
            ctx = SessionContext(state=gstate(d, 0))
            for ex in d.turns:
                row, g = old[ex.example_id], ex.gold
                utt = ex.realization.utterance
                gold_after = gstate(d, g.state_after_version)
                new = dict(row, raw_output=None, details={})
                new_ctx = ctx
                if row["parsed"]:
                    turn = parse_turn_semantic(row["raw_output"], turn_id=ex.turn_id, text=utt)
                    s = step(turn, ctx, system == "P-LLM", utt)
                    new_ctx = s["ctx"]
                    new.update(
                        pred_operation=s["res"].request.operation.value,
                        pred_validation=s["result"].validation.value,
                        pred_transition=s["result"].outcome.value,
                        pred_conflicts=sorted({c.type.value for c in s["result"].conflicts}),
                        state_match=new_ctx.state == gold_after,
                    )
                new_rows.append(new)
                keys = ("pred_transition", "pred_validation", "state_match")
                if any(new[k] != row[k] for k in keys):
                    changed.append({
                        "example_id": ex.example_id, "utterance": utt,
                        "gold_transition": row["gold_transition"],
                        "as_run": {k: row[k] for k in keys}, "replay": {k: new[k] for k in keys},
                    })  # fmt: skip
                ctx = replace(new_ctx, state=gold_after)
        (out / f"{system}_predictions.jsonl").write_text(
            "".join(json.dumps(r) + "\n" for r in new_rows)
        )
        summary[system] = {
            "as_run": counts(list(old.values())), "post_fix_replay": counts(new_rows),
            "turns_changed": len(changed), "changed": changed,
        }  # fmt: skip
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    for system, s in summary.items():
        print(system, "turns changed:", s["turns_changed"])
        print("  as run      ", s["as_run"])
        print("  post-fix    ", s["post_fix_replay"])
        for c in s["changed"]:
            print("   ", c["example_id"], repr(c["utterance"]), c["gold_transition"], "|",
                  c["as_run"]["pred_transition"], c["as_run"]["state_match"], "->",
                  c["replay"]["pred_transition"], c["replay"]["state_match"])  # fmt: skip
    print("wrote", out)


if __name__ == "__main__":
    main()
