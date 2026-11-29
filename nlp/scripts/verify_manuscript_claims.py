"""Check every numeric claim in the manuscript against the computed evidence.

    .venv/bin/python scripts/verify_manuscript_claims.py --runs experiments/runs_final \
        --manuscript paper/manuscript.tex --out docs/MANUSCRIPT_CLAIM_CHECK.md

The acceptance criterion for this project is that the software state, the experiment evidence, the
manuscript claims and the reproduction instructions all agree. This script enforces the
manuscript-versus-evidence half of that: each claim below is RECOMPUTED from raw predictions and
then required to appear in the manuscript source. A claim whose computed value is missing from the
text is reported as a drift, so regenerating results cannot silently leave a stale number in the paper.

Claims are listed explicitly rather than scraped, because a scraper cannot know which number in a
sentence is which metric.
"""

import argparse
import json
import math
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_metrics import mcnemar_exact, recompute, wilson


def load(runs: list[Path]) -> dict[str, tuple[dict, list[dict]]]:
    out = {}
    for d in [x for r in runs for x in sorted(r.iterdir())]:
        if not (d / "predictions.jsonl").exists() or not (d / "config.json").exists():
            continue
        cfg = json.loads((d / "config.json").read_text())
        rows = [json.loads(x) for x in (d / "predictions.jsonl").read_text().splitlines() if x.strip()]
        sid = cfg.get("system_id", cfg.get("system"))
        sub = "subset" if cfg.get("per_family_subset") not in (None, "whole split", 0) else "full"
        out[f"{sid}|{sub}"] = (cfg, rows)
    return out


def fmt3(x: float) -> str:
    return f"{x:.3f}"


def ci_raw(metric: dict) -> tuple[float, float]:
    """Wilson interval recomputed from the raw counts; `recompute` stores a 4dp-rounded copy, and
    formatting that to 3dp can shift the last digit (double rounding)."""
    return wilson(metric["numerator"], metric["denominator"])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=Path, nargs="+", required=True)
    ap.add_argument("--manuscript", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    runs = load(a.runs)
    tex = a.manuscript.read_text()
    table = (a.manuscript.parent / "generated" / "table_main.tex")
    tex_all = tex + (table.read_text() if table.exists() else "")

    claims: list[tuple[str, str, Callable[[], Any]]] = []

    def add(desc: str, key: str, fn: Callable[[], Any]) -> None:
        claims.append((desc, key, fn))

    if "llm|subset" in runs:
        r = recompute(runs["llm|subset"][1])
        add("P-LLM state exact match (subset)", "state", lambda r=r: fmt3(r["state_exact_match"]["value"]))
        add("P-LLM state CI lower", "ci", lambda r=r: fmt3(ci_raw(r["state_exact_match"])[0]))
        add("P-LLM state CI upper", "ci", lambda r=r: fmt3(ci_raw(r["state_exact_match"])[1]))
        add("P-LLM operation accuracy", "op", lambda r=r: fmt3(r["operation_accuracy"]["numerator"] / r["operation_accuracy"]["denominator"]))
        add("P-LLM wrong commits numerator", "wrong", lambda r=r: str(r["wrong_commit_rate"]["numerator"]))
        add("P-LLM wrong commits denominator", "wrong", lambda r=r: str(r["wrong_commit_rate"]["denominator"]))
        add("P-LLM false rejections numerator", "falserej", lambda r=r: str(r["false_rejection_rate"]["numerator"]))
    if "llm|full" in runs:
        r = recompute(runs["llm|full"][1])
        add("P-LLM state exact (full)", "state", lambda r=r: fmt3(r["state_exact_match"]["value"]))
        add("P-LLM state CI lower (full)", "ci", lambda r=r: fmt3(ci_raw(r["state_exact_match"])[0]))
        add("P-LLM state CI upper (full)", "ci", lambda r=r: fmt3(ci_raw(r["state_exact_match"])[1]))
        add("P-LLM operation accuracy (full)", "op", lambda r=r: fmt3(r["operation_accuracy"]["value"]))
        add("P-LLM interpreted numerator (full)", "interp", lambda r=r: f"{r['interpreted']['numerator']:,}".replace(",", "{,}"))
        add("P-LLM unsafe (full)", "unsafe", lambda r=r: f"{r['unsafe_commit_rate']['numerator']} of the {r['unsafe_commit_rate']['denominator']}")
        add("P-LLM wrong commits numerator (full)", "wrong", lambda r=r: str(r["wrong_commit_rate"]["numerator"]))
        add("P-LLM wrong commits denominator (full)", "wrong", lambda r=r: str(r["wrong_commit_rate"]["denominator"]))
        add("P-LLM false rejections numerator (full)", "falserej", lambda r=r: str(r["false_rejection_rate"]["numerator"]))
    if "llm_nocontext|full" in runs:
        r = recompute(runs["llm_nocontext|full"][1])
        add("B2 state exact (full)", "state", lambda r=r: fmt3(r["state_exact_match"]["value"]))
        add("B2 unsafe (full)", "unsafe", lambda r=r: f"{r['unsafe_commit_rate']['numerator']} of 300")
    if "llm|full" in runs and "llm_nocontext|full" in runs:
        mc = {x["example_id"]: x for x in runs["llm|full"][1]}
        ma = {x["example_id"]: x for x in runs["llm_nocontext|full"][1]}
        sh = set(mc) & set(ma)
        b = sum(1 for i in sh if mc[i]["state_match"] and not ma[i]["state_match"])
        c = sum(1 for i in sh if ma[i]["state_match"] and not mc[i]["state_match"])
        add("context discordant b (full)", "context", lambda b=b: str(b))
        add("context discordant c (full)", "context", lambda c=c: str(c))
    if "rules|full" in runs:
        r = recompute(runs["rules|full"][1])
        add("P-rules state exact (full)", "state", lambda r=r: fmt3(r["state_exact_match"]["value"]))
        add("P-rules operation accuracy (full)", "op", lambda r=r: fmt3(r["operation_accuracy"]["value"]))
        add("P-rules unparsed (full)", "interp", lambda r=r: str(r["interpreted"]["denominator"] - r["interpreted"]["numerator"]))
    if "rules|subset" in runs:
        r = recompute(runs["rules|subset"][1])
        add("P-rules state exact (subset)", "state", lambda r=r: fmt3(r["state_exact_match"]["value"]))
        add("P-rules operation accuracy (subset)", "op", lambda r=r: fmt3(r["operation_accuracy"]["value"]))
        add("P-rules unparsed turns (subset)", "interp", lambda r=r: str(r["interpreted"]["denominator"] - r["interpreted"]["numerator"]))
    if "rules|full" in runs and "rules_novalidation|full" in runs:
        rr = recompute(runs["rules|full"][1])
        ra = recompute(runs["rules_novalidation|full"][1])
        add("validator-on unsafe commits (full)", "ablation", lambda rr=rr: f"{rr['unsafe_commit_rate']['numerator']}/{rr['unsafe_commit_rate']['denominator']}")
        add("validator-off unsafe commits (full)", "ablation", lambda ra=ra: f"{ra['unsafe_commit_rate']['numerator']}/{ra['unsafe_commit_rate']['denominator']}")
        mc = {r["example_id"]: r for r in runs["rules|full"][1]}
        ma = {r["example_id"]: r for r in runs["rules_novalidation|full"][1]}
        shared = set(mc) & set(ma)
        b = sum(1 for i in shared if mc[i]["state_match"] and not ma[i]["state_match"])
        c = sum(1 for i in shared if ma[i]["state_match"] and not mc[i]["state_match"])
        add("ablation discordant (validator-on only)", "ablation", lambda b=b: str(b))
        add("ablation discordant (validator-off only)", "ablation", lambda c=c: str(c))
        p = mcnemar_exact(b, c)
        exp = math.floor(math.log10(p)) if p > 0 else 0
        add("ablation McNemar exponent", "ablation", lambda exp=exp: f"10^{{{exp}}}")

    findings, rows_out = [], []
    for desc, key, fn in claims:
        try:
            val = fn()
        except Exception as err:
            findings.append(f"{desc}: could not compute ({type(err).__name__})")
            rows_out.append((desc, key, "ERROR", "—"))
            continue
        present = val in tex_all
        rows_out.append((desc, key, val, "yes" if present else "**NO**"))
        if not present:
            findings.append(f"{desc}: computed `{val}` does not appear in the manuscript")

    out = ["# Manuscript claim check (generated by scripts/verify_manuscript_claims.py)\n",
           f"Each value is recomputed from `{a.runs}` and then required to appear in "
           f"`{a.manuscript.name}` (or the table it includes). A missing value means the manuscript "
           "has drifted from the evidence.\n",
           "| claim | group | computed | appears in manuscript |", "|---|---|---|---|"]  # fmt: skip
    out += [f"| {d} | {k} | `{v}` | {p} |" for d, k, v, p in rows_out]
    out += ["", f"**{len(findings)} drift(s) found.**" if findings else
            "**No drift: every checked claim matches the computed evidence.**"]  # fmt: skip
    out += [f"- {f}" for f in findings]
    a.out.write_text("\n".join(out) + "\n")
    print("\n".join(out))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
