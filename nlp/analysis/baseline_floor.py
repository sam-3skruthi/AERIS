# ruff: noqa: E501  (research analysis script)
"""Copy-input floor and existing systems on identical turns, split by whether gold changes state.

Read-only, no model calls. The copy-input baseline returns the previous state unchanged, so it
matches gold exactly when the gold state does not change; this is computed from frozen gold states.

    .venv/bin/python analysis/baseline_floor.py --out experiments/audit_phase2/baseline_floor.json
"""

import argparse
import json
from pathlib import Path
from typing import Any

SPLIT = Path("data/processed/final_v1/splits/test.jsonl")
RUNS = {
    "P-LLM": "experiments/runs_fullsplit/20261125T154024Z_llm_test",
    "B2 (context-free LLM)": "experiments/runs_fullsplit/20261125T154025Z_llm_nocontext_test",
    "P-rules": "experiments/runs_final/20261123T180135Z_rules_test",
    "B0 (rules, no context)": "experiments/runs_final/20261123T180138Z_rules_nocontext_test",
}
B1 = "experiments/runs_b1/20261126T050006Z_b1_wholestate_test"


def same_content(a: dict[str, Any], b: dict[str, Any]) -> bool:
    skip = {"state_version", "metadata"}
    return {k: v for k, v in a.items() if k not in skip} == {k: v for k, v in b.items() if k not in skip}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    changes: dict[str, bool] = {}
    gold_transition: dict[str, str] = {}
    for line in SPLIT.read_text().splitlines():
        d = json.loads(line)
        states = {s["state_version"]: s for s in d["states"]}
        for t in d["turns"]:
            g = t["gold"]
            changes[t["example_id"]] = not same_content(states[g["state_before_version"]], states[g["state_after_version"]])
            gold_transition[t["example_id"]] = g["transition"]
    if any(changes[i] != (gold_transition[i] == "COMMITTED") for i in changes):
        raise SystemExit("gold transition and gold state change disagree")
    b1_ids = [json.loads(x)["example_id"] for x in (Path(B1) / "predictions.jsonl").read_text().splitlines()]
    report: dict[str, Any] = {}
    for scope, ids in (("full test split", list(changes)), ("B1 283-turn subset", b1_ids)):
        n_change = sum(changes[i] for i in ids)
        table = {"copy-input floor": {"state_exact": [len(ids) - n_change, len(ids)],
                                      "exact_on_unchanged": [len(ids) - n_change, len(ids) - n_change],
                                      "exact_on_changing": [0, n_change]}}  # fmt: skip
        sources = dict(RUNS)
        if scope.startswith("B1"):
            sources["B1 (whole state)"] = B1
        for name, run in sources.items():
            rows = {r["example_id"]: r for r in map(json.loads, (Path(run) / "predictions.jsonl").read_text().splitlines())}
            flag = "state_match" if "state_match" in rows[ids[0]] else "state_exact_match"
            table[name] = {
                "state_exact": [sum(bool(rows[i][flag]) for i in ids), len(ids)],
                "exact_on_unchanged": [sum(bool(rows[i][flag]) for i in ids if not changes[i]), len(ids) - n_change],
                "exact_on_changing": [sum(bool(rows[i][flag]) for i in ids if changes[i]), n_change],
            }
        report[scope] = table
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2))
    for scope, table in report.items():
        print(scope)
        for name, v in table.items():
            print(f"  {name:24}" + "  ".join(f"{k}={x[0]}/{x[1]}" for k, x in v.items()))


if __name__ == "__main__":
    main()
