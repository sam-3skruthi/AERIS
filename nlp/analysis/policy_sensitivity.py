# ruff: noqa: E501  (one-off research analysis; long report strings)
"""POST-HOC sensitivity analysis: re-score saved runs with each dialogue's RECORDED validator policy.

Found during the safety audit: the dataset gold was produced with ``dataset.generator.validator_for(policy)``
(12 of 252 test dialogues use the ``strict`` priority policy) while ``evaluation.runner`` always builds the
default ``RuleValidator()`` (``top_only``). This script changes NO system or validation code: it calls the
unmodified ``runner._run_turn`` and swaps in the dataset's own validator factory. LLM systems replay their
saved raw outputs (no model calls; the model never sees the validator policy, so its inputs are unchanged).
Mode ``as-run`` must reproduce the stored predictions exactly (fidelity check) before ``policy`` is trusted.

    .venv/bin/python analysis/policy_sensitivity.py --systems llm llm_nocontext --out analysis/out
"""

import argparse
import json
from dataclasses import asdict, replace
from pathlib import Path
from typing import Any

from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset import read_dialogues
from missionstate.dataset.generator import validator_for
from missionstate.evaluation.runner import SystemSpec, _gold_state, _run_turn
from missionstate.parsing import ParserError, RuleBasedInterpreter
from missionstate.parsing.structured import parse_turn_semantic
from missionstate.validation import RuleValidator

SPLIT = Path("data/processed/final_v1/splits/test.jsonl")
FULL = {  # system id -> (run dir, use_context, validate)
    "llm": ("experiments/runs_fullsplit/20261125T154024Z_llm_test", True, True),
    "llm_nocontext": (
        "experiments/runs_fullsplit/20261125T154025Z_llm_nocontext_test",
        False,
        True,
    ),
    "rules": ("experiments/runs_final/20261123T180135Z_rules_test", True, True),
    "rules_nocontext": (
        "experiments/runs_final/20261123T180138Z_rules_nocontext_test",
        False,
        True,
    ),
    "rules_novalidation": (
        "experiments/runs_final/20261123T180140Z_rules_novalidation_test",
        True,
        False,
    ),
}
COMPARE = ["parsed", "pred_operation", "pred_validation", "pred_transition", "pred_conflicts",
           "state_match", "request_match", "reference_ok"]  # fmt: skip


class Replay:
    name = "replay"

    def __init__(self, rows: dict[str, dict[str, Any]]) -> None:
        self.rows, self.current = rows, ""

    def interpret(self, text: str, turn_id: int, context: object) -> Any:
        row = self.rows[self.current]
        if not row["parsed"]:
            raise ParserError(row["error"] or "stored parser failure")
        return parse_turn_semantic(row["raw_output"], turn_id=turn_id, text=text)


def run(sid: str, dialogues: list[Any], policy_aware: bool) -> list[dict[str, Any]]:
    run_dir, use_context, validate = FULL[sid]
    stored = {r["example_id"]: r for r in (json.loads(x) for x in
              (Path(run_dir) / "predictions.jsonl").read_text().splitlines())}  # fmt: skip
    interp: Any = Replay(stored) if sid.startswith("llm") else RuleBasedInterpreter()
    spec = SystemSpec(sid, interp, use_context, validate)
    resolver, out = ContextResolver(), []
    for d in dialogues:
        ctx = SessionContext(state=_gold_state(d, 0))
        for ex in d.turns:
            if isinstance(interp, Replay):
                interp.current = ex.example_id
            validator = None
            if validate:
                validator = validator_for(ex.policy) if policy_aware else RuleValidator()
            p, new_ctx = _run_turn(spec, ex, ctx, resolver, validator)
            gold_after = _gold_state(d, ex.gold.state_after_version)
            p.state_match = new_ctx.state == gold_after
            out.append(asdict(p))
            ctx = replace(new_ctx, state=gold_after)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--systems", nargs="+", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--label", default="")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    dialogues = read_dialogues(SPLIT)
    summary = {}
    for sid in a.systems:
        stored = {r["example_id"]: r for r in (json.loads(x) for x in
                  (Path(FULL[sid][0]) / "predictions.jsonl").read_text().splitlines())}  # fmt: skip
        as_run = run(sid, dialogues, policy_aware=False)
        mism = []
        for r in as_run:
            s = stored[r["example_id"]]
            for k in COMPARE:
                x, y = r[k], s[k]
                if k == "pred_conflicts":
                    x, y = sorted(x), sorted(y)
                if x != y:
                    mism.append((r["example_id"], k, y, x))
                    break
        corrected = run(sid, dialogues, policy_aware=True)
        for name, rows in (("asrun", as_run), ("policy", corrected)):
            (a.out / f"{sid}_{name}{a.label}.jsonl").write_text(
                "".join(json.dumps(r) + "\n" for r in rows)
            )
        changed = [r["example_id"] for r, q in zip(as_run, corrected, strict=True)
                   if any(r[k] != q[k] for k in COMPARE)]  # fmt: skip
        summary[sid] = {"turns": len(as_run), "fidelity_mismatches_vs_stored": len(mism),
                        "mismatch_examples": mism[:5], "turns_changed_by_policy_fix": len(changed),
                        "changed_ids": changed}  # fmt: skip
        print(
            sid,
            {
                k: summary[sid][k]
                for k in ("turns", "fidelity_mismatches_vs_stored", "turns_changed_by_policy_fix")
            },
        )
    (a.out / f"policy_summary{a.label}.json").write_text(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
