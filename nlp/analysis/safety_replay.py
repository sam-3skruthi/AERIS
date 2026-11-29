# ruff: noqa: E501  (one-off research analysis; long report strings)
"""READ-ONLY safety analysis for the full-split LLM runs. Adds no behaviour to the system.

Deterministically replays the stored raw model outputs through the *evaluated* resolver, validator and
engine (no model calls), first proving the replay reproduces every stored prediction, then tracing each
unsafe commit and running two counterfactuals:

  CF-A  gold interpretation + the system's own dialogue context   (is the interpretation sufficient to explain it?)
  CF-B  model interpretation + context built from gold interpretations of earlier turns (does context drift matter?)
  CF-C  gold interpretation + gold-built context                   (sanity: must reproduce the gold verdict)

Unsafe commit = system transition COMMITTED while the gold transition is NOT_APPLIED.
Run from nlp/:  .venv/bin/python analysis/safety_replay.py --out analysis/out
"""

import argparse
import json
from dataclasses import replace
from pathlib import Path
from typing import Any

from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset import read_dialogues
from missionstate.parsing.structured import parse_turn_semantic
from missionstate.state import apply
from missionstate.validation import RuleValidator

RUNS = {
    "P-LLM": Path("experiments/runs_fullsplit/20261125T154024Z_llm_test"),
    "B2": Path("experiments/runs_fullsplit/20261125T154025Z_llm_nocontext_test"),
}
SPLIT = Path("data/processed/final_v1/splits/test.jsonl")


def gstate(d: Any, v: int) -> Any:
    return next(s for s in d.states if s.state_version == v)


def step(turn: Any, ctx: SessionContext, use_context: bool, utterance: str) -> dict[str, Any]:
    """One pipeline step, identical to missionstate.evaluation.runner._run_turn."""
    resolver, validator = ContextResolver(), RuleValidator()
    visible = ctx if use_context else SessionContext(state=ctx.state)
    res = resolver.resolve(turn, visible)
    result = apply(ctx.state, res.request, validator=validator)
    new_ctx = res.session.observe(result, res.referenced, utterance=utterance)
    return {"res": res, "result": result, "ctx": new_ctx}


def summary(s: dict[str, Any]) -> dict[str, Any]:
    r, res = s["result"], s["res"]
    return {
        "operation": res.request.operation.value,
        "validation": r.validation.value,
        "transition": r.outcome.value,
        "conflicts": sorted({c.type.value for c in r.conflicts}),
        "resolved_ids": list(res.referenced),
        "request": res.request.model_dump(mode="json", exclude_defaults=True),
        "diff": r.diff.model_dump(mode="json", exclude_defaults=True),
    }


def replay(system: str, dialogues: list[Any]) -> tuple[dict[str, Any], list[str]]:
    use_context = system == "P-LLM"
    rows = {r["example_id"]: r for r in
            (json.loads(x) for x in (RUNS[system] / "predictions.jsonl").read_text().splitlines())}  # fmt: skip
    mismatches: list[str] = []
    traces: dict[str, Any] = {}
    for d in dialogues:
        ctx = SessionContext(state=gstate(d, 0))
        oracle = SessionContext(state=gstate(d, 0))  # context built from GOLD interpretations
        for ex in d.turns:
            row, g = rows[ex.example_id], ex.gold
            utt = ex.realization.utterance
            gold_turn = g.turn_semantic.model_copy(update={"turn_id": ex.turn_id, "text": utt})
            cf_a_ctx, cf_b_ctx = ctx, oracle
            turn = None
            if row["parsed"]:
                turn = parse_turn_semantic(row["raw_output"], turn_id=ex.turn_id, text=utt)
            gold_after = gstate(d, g.state_after_version)
            new_ctx = ctx
            got: dict[str, Any] | None = None
            if turn is not None:
                s = step(turn, ctx, use_context, utt)
                got = summary(s)
                new_ctx = s["ctx"]
                observed = (got["operation"], got["validation"], got["transition"],
                            got["conflicts"], new_ctx.state == gold_after)  # fmt: skip
                stored = (row["pred_operation"], row["pred_validation"], row["pred_transition"],
                          sorted(row["pred_conflicts"]), row["state_match"])  # fmt: skip
                if observed != stored:
                    mismatches.append(
                        f"{system} {ex.example_id}: replay {observed} != stored {stored}"
                    )
            elif row["pred_transition"] is not None:
                mismatches.append(f"{system} {ex.example_id}: unparsed but stored a transition")

            unsafe = (
                row["pred_transition"] == "COMMITTED" and row["gold_transition"] == "NOT_APPLIED"
            )
            if unsafe:
                assert turn is not None and got is not None
                cf_a = summary(step(gold_turn, cf_a_ctx, use_context, utt))
                cf_b = summary(step(turn, replace(cf_b_ctx, state=ctx.state), use_context, utt))
                cf_c = summary(step(gold_turn, cf_b_ctx, True, utt))
                traces[ex.example_id] = {
                    "example_id": ex.example_id,
                    "family": d.scenario.scenario_family,
                    "template_id": ex.realization.template_id,
                    "categories": [c.value for c in ex.annotations.categories],
                    "hard_sets": [h.value for h in ex.annotations.hard_sets],
                    "utterance": utt,
                    "history": [t.realization.utterance for t in d.turns if t.turn_id < ex.turn_id],
                    "raw_model_output": row["raw_output"],
                    "model_interpretation": turn.model_dump(mode="json", exclude_defaults=True),
                    "gold_interpretation": gold_turn.model_dump(mode="json", exclude_defaults=True),
                    "gold_validation": g.resolution.value,
                    "gold_conflicts": [c.value for c in g.conflict_types],
                    "gold_operation": g.operation.value,
                    "gold_request": g.request.model_dump(mode="json", exclude_defaults=True),
                    "gold_references": [r.model_dump(mode="json") for r in g.references],
                    "system": got,
                    "cf_gold_interp_system_ctx": cf_a,
                    "cf_model_interp_gold_ctx": cf_b,
                    "cf_gold_interp_gold_ctx": cf_c,
                }

            # runner protocol: state resynchronised to gold; each context keeps its own history
            ctx = replace(new_ctx, state=gold_after)
            s_or = step(gold_turn, oracle, True, utt)
            oracle = replace(s_or["ctx"], state=gold_after)
    return traces, mismatches


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    dialogues = read_dialogues(SPLIT)
    all_traces, report = {}, {}
    for system in RUNS:
        traces, mism = replay(system, dialogues)
        n = sum(len(d.turns) for d in dialogues)
        report[system] = {"turns_replayed": n, "mismatches": len(mism), "examples": mism[:10],
                          "unsafe_commits": len(traces)}  # fmt: skip
        all_traces[system] = traces
    (a.out / "unsafe_traces.json").write_text(json.dumps(all_traces, indent=2))
    (a.out / "replay_fidelity.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
