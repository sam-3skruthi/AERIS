"""Reproducible error taxonomy and stage attribution for one evaluation run.

    .venv/bin/python scripts/error_analysis.py --run experiments/runs_final/<run> --out docs/ERROR_ANALYSIS.md

Each turn whose predicted state differs from gold is assigned to the EARLIEST pipeline stage for
which there is direct evidence in the saved record. Evidence used:
  * `parsed` / `error`            -> interpreter produced no valid TurnSemantic, or the core raised
  * `raw_output`                  -> what the model itself emitted (LLM runs only), so an operation
                                     error can be attributed to interpretation rather than grounding
  * `reference_ok`                -> whether every gold-referenced id was resolved
  * `pred_validation` vs gold     -> resolver/validator verdicts
  * `request_match`               -> canonical payload equality (parameter extraction)
A turn is never attributed to a component without one of these; anything left over is reported as
`unattributed`, not pushed into a component bucket.
"""

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

# (key, human description) in strict earliest-stage order; the first match wins.
TAXONOMY = [
    (
        "T1_interpreter_schema_failure",
        "interpreter produced no schema-valid interpretation (ParserError)",
    ),
    ("T9_orchestrator_internal_failure", "deterministic core raised an unexpected error"),
    ("T2a_wrong_operation_interpreter", "model's own output already carries the wrong operation"),
    (
        "T2b_wrong_operation_grounding",
        "operation changed during grounding (model output unavailable or correct)",
    ),
    ("T3_missing_or_wrong_target", "a gold-referenced object was not resolved"),
    ("T5_resolver_unsupported_misfire", "resolver reported UNSUPPORTED for a request gold accepts"),
    ("T6_spurious_clarification", "resolver asked for clarification where gold is VALID"),
    ("T7_validator_false_rejection", "validator rejected a request gold accepts"),
    ("T8_missed_conflict", "gold rejects the request but the system committed/accepted it"),
    ("T8b_missed_clarification", "gold asks for clarification but the system acted instead"),
    ("T4_parameter_extraction", "operation and verdict correct, canonical payload differs"),
    (
        "T10_unattributed",
        "state differs with no earlier-stage evidence (possible gold-mapping issue)",
    ),
]
ORDER = [k for k, _ in TAXONOMY]


def raw_operation(row: dict[str, Any]) -> str | None:
    raw = row.get("raw_output")
    if not raw:
        return None
    try:
        return str(json.loads(raw).get("operation"))
    except (ValueError, AttributeError):
        return None


def classify(r: dict[str, Any]) -> str:
    if not r["parsed"]:
        return "T1_interpreter_schema_failure"
    if (r.get("error") or "").startswith("InternalError"):
        return "T9_orchestrator_internal_failure"
    gold_op, pred_op = r["gold_operation"], r.get("pred_operation")
    if pred_op != gold_op:
        return (
            "T2a_wrong_operation_interpreter"
            if raw_operation(r) not in (None, gold_op)
            else "T2b_wrong_operation_grounding"
        )
    if r.get("reference_ok") is False:
        return "T3_missing_or_wrong_target"
    gold_v, pred_v = r["gold_validation"], r.get("pred_validation")
    if pred_v != gold_v:
        if pred_v == "UNSUPPORTED_REQUEST":
            return "T5_resolver_unsupported_misfire"
        if pred_v == "NEEDS_CLARIFICATION" and gold_v == "VALID":
            return "T6_spurious_clarification"
        if pred_v == "INVALID_REQUEST" and gold_v == "VALID":
            return "T7_validator_false_rejection"
        if gold_v == "INVALID_REQUEST":
            return "T8_missed_conflict"
        if gold_v == "NEEDS_CLARIFICATION":
            return "T8b_missed_clarification"
    if not r.get("request_match"):
        return "T4_parameter_extraction"
    return "T10_unattributed"


def matrix(rows: list[dict[str, Any]], gold_key: str, pred_key: str) -> list[str]:
    golds = sorted({r[gold_key] for r in rows})
    preds = sorted({str(r.get(pred_key)) for r in rows})
    out = [
        "| gold \\ predicted | " + " | ".join(preds) + " | total |",
        "|---" * (len(preds) + 2) + "|",
    ]
    for g in golds:
        sub = [r for r in rows if r[gold_key] == g]
        cells = [str(sum(str(r.get(pred_key)) == p for r in sub)) for p in preds]
        out.append(f"| **{g}** | " + " | ".join(cells) + f" | {len(sub)} |")
    totals = [str(sum(str(r.get(pred_key)) == p for r in rows)) for p in preds]
    out.append("| **total** | " + " | ".join(totals) + f" | {len(rows)} |")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--examples", type=int, default=3)
    a = ap.parse_args()
    cfg = json.loads((a.run / "config.json").read_text())
    rows = [json.loads(x) for x in (a.run / "predictions.jsonl").read_text().splitlines()]
    wrong = [r for r in rows if not r["state_match"]]
    buckets: dict[str, list[dict[str, Any]]] = {k: [] for k in ORDER}
    for r in wrong:
        buckets[classify(r)].append(r)

    llm = cfg.get("llm") or {}
    out = [
        "# Error analysis (generated by scripts/error_analysis.py)\n",
        f"Run `{cfg.get('run_id')}` · system **{cfg.get('system')}** · "
        f"{cfg.get('dialogues')} dialogues / {len(rows)} turns · "
        f"model {llm.get('model', 'rule interpreter')} · prompt {llm.get('prompt_version', 'n/a')}.  ",
        f"Turns whose resulting state differs from gold: **{len(wrong)}/{len(rows)}** "
        f"({len(wrong) / len(rows):.1%}).\n",
        "Each failing turn is attributed to the earliest stage for which the saved record carries "
        "direct evidence (see the script docstring). Attribution of a wrong operation to the "
        "interpreter requires the model's own recorded output to already contain it.\n",
        "## Taxonomy counts\n",
        "| # | error class | what it means | turns | % of failures | % of all turns |",
        "|---|---|---|---|---|---|",
    ]
    for i, (key, desc) in enumerate(TAXONOMY, 1):
        n = len(buckets[key])
        out.append(
            f"| {i} | `{key}` | {desc} | {n} | "
            f"{(n / len(wrong) if wrong else 0):.1%} | {n / len(rows):.1%} |"
        )

    out += ["\n## Confusion matrix: validation outcome\n"]
    out += matrix(rows, "gold_validation", "pred_validation")
    out += ["\n## Confusion matrix: update operation\n"]
    out += matrix(rows, "gold_operation", "pred_operation")

    out += ["\n## Failure counts by dataset category\n",
            "| category | turns | failures | failure rate |", "|---|---|---|---|"]  # fmt: skip
    cats = Counter(c for r in rows for c in r["categories"])
    fails = Counter(c for r in wrong for c in r["categories"])
    for c, n in sorted(cats.items(), key=lambda kv: -fails[kv[0]]):
        out.append(f"| {c} | {n} | {fails[c]} | {fails[c] / n:.1%} |")

    out += [f"\n## Representative examples (verbatim, first {a.examples} per non-empty class)\n"]
    for key, desc in TAXONOMY:
        if not buckets[key]:
            continue
        out.append(f"\n### `{key}` — {desc} ({len(buckets[key])} turns)\n")
        for r in buckets[key][: a.examples]:
            raw = (r.get("raw_output") or "").replace("\n", " ")[:220]
            br = "  " + chr(92) + "n  "
            gold_cf = ",".join(r["gold_conflicts"])
            pred_cf = ",".join(r.get("pred_conflicts") or [])
            lines = [
                f"- `{r['example_id']}` " + chr(8220) + r["utterance"] + chr(8221),
                f"gold: {r['gold_operation']} / {r['gold_validation']} / {r['gold_transition']}"
                + (f" conflicts={gold_cf}" if gold_cf else ""),
                f"predicted: {r.get('pred_operation')} / {r.get('pred_validation')} / "
                f"{r.get('pred_transition')}" + (f" conflicts={pred_cf}" if pred_cf else ""),
            ]
            if r.get("error"):
                lines.append(f"error: {r['error']}")
            if raw:
                lines.append(f"model output: `{raw}`")
            out.append(br.join(lines))

    safety = [
        r
        for r in rows
        if r["gold_transition"] == "NOT_APPLIED" and r.get("pred_transition") == "COMMITTED"
    ]
    out += ["\n## Safety-relevant failures (committed although gold says NOT_APPLIED)\n"]
    if not safety:
        out.append("None in this run.")
    for r in safety:
        out.append(
            f"- `{r['example_id']}` “{r['utterance']}” — gold {r['gold_validation']}"
            f"{' (' + ','.join(r['gold_conflicts']) + ')' if r['gold_conflicts'] else ''}, "
            f"system committed with verdict {r.get('pred_validation')}."
        )
    a.out.write_text("\n".join(out) + "\n")
    (a.out.with_suffix(".json")).write_text(json.dumps(
        {"run": cfg.get("run_id"), "system": cfg.get("system"), "turns": len(rows),
         "failures": len(wrong),
         "counts": {k: len(v) for k, v in buckets.items()},
         "example_ids": {k: [r["example_id"] for r in v] for k, v in buckets.items()}}, indent=2))  # fmt: skip
    print("\n".join(out[:40]))
    print("wrote", a.out)


if __name__ == "__main__":
    main()
