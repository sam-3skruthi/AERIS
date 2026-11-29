"""Generate LaTeX tables for the manuscript from experiments/runs/*/predictions.jsonl.

Run from nlp/:  .venv/bin/python paper/make_tables.py
Numbers are computed, never typed. Only runs whose config has the final-code marker
(run ids listed in paper/generated/runs_used.json) are used.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, "scripts")
from analyze_runs import mcnemar_exact, wilson  # noqa: E402

RUNS = Path("experiments/runs")
OUT = Path("paper/generated")
ORDER = [("llm", "P-LLM (proposed)"), ("llm_nocontext", "B2 LLM, no context"),
         ("rules", "P-rules"), ("rules_nocontext", "B0 rules, no context"),
         ("rules_novalidation", "A1 rules, no validator")]  # fmt: skip


def load() -> dict[tuple[str, str], tuple[dict, list[dict]]]:
    out = {}
    dirs = [x for r in (RUNS if isinstance(RUNS, list) else [RUNS]) for x in sorted(r.iterdir())]
    for d in dirs:
        if not (d / "predictions.jsonl").exists():
            continue
        cfg = json.loads((d / "config.json").read_text())
        rows = [json.loads(x) for x in (d / "predictions.jsonl").read_text().splitlines()]
        sid = cfg.get("system_id", cfg["system"])
        out[(sid, str(cfg["per_family_subset"]))] = (cfg, rows)
    return out


def ci(k: int, n: int) -> str:
    lo, hi = wilson(k, n)
    return f"{k / n:.3f} [{lo:.3f},{hi:.3f}]" if n else "n/a"


def main() -> None:
    global RUNS, OUT
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=Path, nargs="+", default=[RUNS])
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args()
    RUNS, OUT = a.runs, a.out
    runs = load()
    OUT.mkdir(exist_ok=True)
    (OUT / "runs_used.json").write_text(json.dumps(
        {f"{s}|{sub}": c["run_id"] for (s, sub), (c, _) in runs.items()}, indent=1))  # fmt: skip
    lines = []
    for subset, label in (
        ("3", "LLM-matched subset (48 dialogues)"),
        ("whole split", "whole test split (252 dialogues)"),
    ):
        for sid, name in ORDER:
            if (sid, subset) not in runs:
                continue
            cfg, r = runs[(sid, subset)]
            n = len(r)
            na = [x for x in r if x["gold_transition"] == "NOT_APPLIED"]
            gc = [x for x in r if x["gold_transition"] == "COMMITTED"]
            pc = [x for x in r if x["pred_transition"] == "COMMITTED"]
            lines.append((subset, name, n,
                          ci(sum(x["parsed"] for x in r), n),
                          ci(sum(x["pred_operation"] == x["gold_operation"] for x in r), n),
                          ci(sum(x["state_match"] for x in r), n),
                          f"{sum(x['pred_transition'] == 'COMMITTED' for x in na)}/{len(na)}",
                          f"{sum(not x['state_match'] for x in pc)}/{len(pc)}",
                          f"{sum(x['pred_transition'] != 'COMMITTED' for x in gc)}/{len(gc)}"))  # fmt: skip
    tex = ["\\begin{tabular}{llrcccccc}", "\\toprule",
           "Subset & System & $n$ & Interpreted & Op. acc. & State exact & Unsafe & Wrong & False rej.\\\\",
           "\\midrule"]  # fmt: skip
    for s, name, n, a, b, c, u, w, f in lines:
        tex.append(
            f"{'subset' if s == '3' else 'full'} & {name} & {n} & {a} & {b} & {c} & {u} & {w} & {f}\\\\"
        )
    tex += ["\\bottomrule", "\\end{tabular}"]
    (OUT / "table_main.tex").write_text("\n".join(tex) + "\n")

    paired = []
    for a, b in (
        ("llm", "llm_nocontext"),
        ("rules", "rules_nocontext"),
        ("rules", "rules_novalidation"),
    ):
        for sub in ("3", "whole split"):
            if (a, sub) in runs and (b, sub) in runs:
                ma = {x["example_id"]: x for x in runs[(a, sub)][1]}
                mb = {x["example_id"]: x for x in runs[(b, sub)][1]}
                ids = ma.keys() & mb.keys()
                oa = sum(ma[i]["state_match"] and not mb[i]["state_match"] for i in ids)
                ob = sum(mb[i]["state_match"] and not ma[i]["state_match"] for i in ids)
                paired.append({"a": a, "b": b, "subset": sub, "shared_turns": len(ids),
                               "a_only_correct": oa, "b_only_correct": ob,
                               "mcnemar_exact_p": mcnemar_exact(oa, ob)})  # fmt: skip
    (OUT / "paired.json").write_text(json.dumps(paired, indent=1))
    print("wrote", OUT, "\n", json.dumps(paired, indent=1))


if __name__ == "__main__":
    main()
