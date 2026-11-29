"""INDEPENDENT verification of every reported metric, recomputed from raw predictions.

    .venv/bin/python scripts/verify_metrics.py --runs experiments/runs_final --out docs/METRIC_VERIFICATION.md

This script deliberately imports NOTHING from ``missionstate.evaluation``: every proportion, interval
and test is implemented here from its definition, so a bug in the evaluation code cannot hide itself.
It then compares the recomputed values against (a) each run's own ``metrics.json``, (b) the generated
markdown reports, and (c) the LaTeX table the manuscript includes, and reports every mismatch.

Exact denominators are printed for every metric, because several of them have different ones
(unsafe-commit is over gold-NOT_APPLIED turns, wrong-commit over predicted commits, false-rejection
over gold-COMMITTED turns). Scopes are never pooled: each run is reported at its own turn count.
"""

import argparse
import json
import math
import random
from pathlib import Path
from typing import Any

PRIMARY_SUBSET = "pronoun_coreference"
SUBSETS: dict[str, dict[str, str]] = {
    "pronoun_coreference": {"category": "coreference"},
    "ellipsis": {"template_prefix": "ellip"},
    "follow_up_modification": {"category": "modify"},
    "override": {"category": "override"},
    "pending_clarification": {"category": "clarification_continuation"},
    "intervening_dialogue": {"hard_set": "hard_long_context"},
}


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (centre - half, centre + half)


def mcnemar_exact(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2**n)


def holm(pvals: dict[str, float]) -> dict[str, float]:
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m, run, adj = len(items), 0.0, {}
    for i, (name, p) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p))
        adj[name] = run
    return adj


def bootstrap_diff(pairs: list[tuple[bool, bool]], reps: int = 10000, seed: int = 20260922):
    if not pairs:
        return (math.nan, math.nan)
    rng = random.Random(seed)
    n = len(pairs)
    diffs = []
    for _ in range(reps):
        s = [pairs[rng.randrange(n)] for _ in range(n)]
        diffs.append(sum(x for x, _ in s) / n - sum(y for _, y in s) / n)
    diffs.sort()
    return (diffs[int(0.025 * reps)], diffs[int(0.975 * reps)])


def recompute(rows: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Every metric with its own explicit denominator."""
    n = len(rows)
    gold_na = [r for r in rows if r["gold_transition"] == "NOT_APPLIED"]
    gold_c = [r for r in rows if r["gold_transition"] == "COMMITTED"]
    pred_c = [r for r in rows if r.get("pred_transition") == "COMMITTED"]
    refs = [r for r in rows if r.get("reference_ok") is not None]

    def m(k: int, d: int, what: str) -> dict[str, Any]:
        lo, hi = wilson(k, d)
        return {"numerator": k, "denominator": d, "denominator_is": what,
                "value": round(k / d, 4) if d else None,
                "ci95": [round(lo, 4), round(hi, 4)] if d else None}  # fmt: skip

    return {
        "interpreted": m(sum(r["parsed"] for r in rows), n, "all turns"),
        "operation_accuracy": m(sum(r.get("pred_operation") == r["gold_operation"] for r in rows), n, "all turns"),
        "validation_outcome_accuracy": m(sum(r.get("pred_validation") == r["gold_validation"] for r in rows), n, "all turns"),
        "transition_outcome_accuracy": m(sum(r.get("pred_transition") == r["gold_transition"] for r in rows), n, "all turns"),
        "request_payload_exact_match": m(sum(bool(r.get("request_match")) for r in rows), n, "all turns"),
        "state_exact_match": m(sum(r["state_match"] for r in rows), n, "all turns"),
        "reference_resolution_accuracy": m(sum(bool(r.get("reference_ok")) for r in refs), len(refs), "turns with a gold reference"),
        "unsafe_commit_rate": m(sum(r.get("pred_transition") == "COMMITTED" for r in gold_na), len(gold_na), "turns whose GOLD transition is NOT_APPLIED"),
        "wrong_commit_rate": m(sum(not r["state_match"] for r in pred_c), len(pred_c), "turns the SYSTEM committed"),
        "false_rejection_rate": m(sum(r.get("pred_transition") != "COMMITTED" for r in gold_c), len(gold_c), "turns whose GOLD transition is COMMITTED"),
    }


def stored_key(metrics: dict[str, Any], prefix: str) -> Any:
    return next((v for k, v in metrics.items() if k.startswith(prefix)), None)


STORED_MAP = {
    "interpreted": "structured_output_validity",
    "operation_accuracy": "operation_accuracy",
    "validation_outcome_accuracy": "validation_outcome_accuracy",
    "transition_outcome_accuracy": "transition_outcome_accuracy",
    "request_payload_exact_match": "request_payload_exact_match",
    "state_exact_match": "mission_state_exact_match",
    "reference_resolution_accuracy": "reference_resolution_accuracy",
    "unsafe_commit_rate": "unsafe_commit_rate",
    "wrong_commit_rate": "wrong_commit_rate",
    "false_rejection_rate": "false_rejection_rate",
}


def labels(split_path: Path) -> dict[str, dict[str, Any]]:
    out = {}
    for line in split_path.read_text().splitlines():
        d = json.loads(line)
        for t in d["turns"]:
            out[t["example_id"]] = {
                "categories": set(t["annotations"]["categories"]),
                "hard_sets": set(t["annotations"]["hard_sets"]),
                "template_id": t["realization"]["template_id"],
            }
    return out


def qualifies(rule: dict[str, str], lab: dict[str, Any]) -> bool:
    if "category" in rule:
        return rule["category"] in lab["categories"]
    if "hard_set" in rule:
        return rule["hard_set"] in lab["hard_sets"]
    return rule["template_prefix"] in lab["template_id"].split(".")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--split", type=Path, default=Path("data/processed/final_v1/splits/test.jsonl"))
    ap.add_argument("--cross-check", type=Path, nargs="*", default=[])
    a = ap.parse_args()

    runs: dict[str, tuple[dict, list[dict], dict]] = {}
    for d in sorted(a.runs.iterdir()):
        if not (d / "predictions.jsonl").exists() or not (d / "metrics.json").exists():
            continue
        cfg = json.loads((d / "config.json").read_text())
        rows = [json.loads(x) for x in (d / "predictions.jsonl").read_text().splitlines() if x.strip()]
        runs[d.name] = (cfg, rows, json.loads((d / "metrics.json").read_text()))

    out = ["# Independent metric verification (generated by scripts/verify_metrics.py)\n",
           "Every value below is recomputed from `predictions.jsonl` by this script, which imports "
           "nothing from the evaluation package. `stored` is the value in the run's own "
           "`metrics.json`. Scopes are reported separately and never pooled.\n"]  # fmt: skip
    mismatches: list[str] = []

    for name, (cfg, rows, stored) in runs.items():
        rec = recompute(rows)
        scope = "whole test split" if cfg.get("per_family_subset") in (None, "whole split", 0) else f"{cfg['per_family_subset']}/family subset"
        out += [f"\n## `{name}`\n",
                f"System **{cfg.get('system')}** · {cfg.get('dialogues')} dialogues · "
                f"**{len(rows)} turns** · {scope} · model {(cfg.get('llm') or {}).get('model', 'rule interpreter')} "
                f"· prompt {(cfg.get('llm') or {}).get('prompt_version', 'n/a')}\n",
                "| metric | numerator / denominator | denominator is | recomputed [95% CI] | stored | agree |",
                "|---|---|---|---|---|---|"]  # fmt: skip
        for key, v in rec.items():
            s = stored_key(stored, STORED_MAP[key])
            agree = s is None or (v["value"] is None and s is None) or (
                v["value"] is not None and abs(float(s) - v["value"]) < 5e-5)
            if not agree:
                mismatches.append(f"{name}: {key} recomputed {v['value']} vs stored {s}")
            ci = f" [{v['ci95'][0]:.3f}, {v['ci95'][1]:.3f}]" if v["ci95"] else ""
            out.append(f"| {key} | {v['numerator']} / {v['denominator']} | {v['denominator_is']} | "
                       f"{v['value']}{ci} | {s if s is not None else '—'} | {'yes' if agree else '**NO**'} |")  # fmt: skip

    # cross-check against generated reports and the LaTeX table
    out += ["\n## Cross-check against generated reports and the manuscript table\n"]
    texts = {}
    for p in [*a.cross_check]:
        if p.exists():
            texts[str(p)] = p.read_text()
    if not texts:
        out.append("No report files supplied to cross-check.")
    for name, (_cfg, rows, _stored) in runs.items():
        rec = recompute(rows)
        for label, key in (("state exact", "state_exact_match"), ("operation acc", "operation_accuracy")):
            val = rec[key]["value"]
            if val is None:
                continue
            # format from the UNROUNDED ratio: rounding twice can shift the 3rd decimal and
            # produce a false "not found" against a correctly rounded table
            exact = rec[key]["numerator"] / rec[key]["denominator"]
            cands = {f"{val}", f"{exact:.3f}", f"{exact:.4f}"}
            found = [f for f, t in texts.items() if any(c in t for c in cands)]
            out.append(f"- `{name}` {label} = {val}: "
                       + (f"present in {', '.join(Path(f).name for f in found)}" if found
                          else "**not found in any supplied report** (check the report is regenerated)"))  # fmt: skip

    # context subsets, recomputed independently
    pairs_available = [(n, c) for n, (c, _, _) in runs.items() if c.get("system_id") in ("llm", "llm_nocontext")]
    ctx = [n for n, c in pairs_available if c["system_id"] == "llm"]
    abl = [n for n, c in pairs_available if c["system_id"] == "llm_nocontext"]
    if ctx and abl:
        rc = {r["example_id"]: r for r in runs[ctx[0]][1]}
        ra = {r["example_id"]: r for r in runs[abl[0]][1]}
        shared = sorted(set(rc) & set(ra))
        lab = labels(a.split)
        out += [f"\n## Pre-registered context subsets, recomputed ({len(shared)} shared turns)\n",
                f"Contextual `{ctx[0]}` vs ablated `{abl[0]}`. Definitions are the registered ones "
                "(frozen dataset labels only). Holm-Bonferroni across the six registered subsets.\n",
                "| subset | n | contextual | ablated | diff [bootstrap 95% CI] | b/c | McNemar p | Holm p |",
                "|---|---|---|---|---|---|---|---|"]  # fmt: skip
        raw_p, rows_out = {}, {}
        for sname, rule in SUBSETS.items():
            ids = [i for i in shared if i in lab and qualifies(rule, lab[i])]
            pairs = [(bool(rc[i]["state_match"]), bool(ra[i]["state_match"])) for i in ids]
            b = sum(1 for x, y in pairs if x and not y)
            c = sum(1 for x, y in pairs if y and not x)
            raw_p[sname] = mcnemar_exact(b, c)
            rows_out[sname] = (ids, pairs, b, c)
        adj = holm(raw_p)
        for sname, (ids, pairs, b, c) in rows_out.items():
            if not ids:
                out.append(f"| {sname} | 0 | — | — | — | — | — | — |")
                continue
            kc, ka = sum(x for x, _ in pairs), sum(y for _, y in pairs)
            lo, hi = bootstrap_diff(pairs)
            star = " **(primary)**" if sname == PRIMARY_SUBSET else ""
            out.append(f"| {sname}{star} | {len(ids)} | {kc}/{len(ids)} = {kc / len(ids):.3f} | "
                       f"{ka}/{len(ids)} = {ka / len(ids):.3f} | {(kc - ka) / len(ids):+.3f} "
                       f"[{lo:+.3f}, {hi:+.3f}] | {b}/{c} | {raw_p[sname]:.4g} | {adj[sname]:.4g} |")  # fmt: skip
        p_primary = adj[PRIMARY_SUBSET]
        verdict = ("**FAILS**" if p_primary >= 0.05 else "**succeeds**")
        out += [f"\n**Primary endpoint ({PRIMARY_SUBSET}): {verdict}** at alpha = 0.05 after "
                f"Holm correction (adjusted p = {p_primary:.4g}).",
                "Subsets other than the primary endpoint are exploratory: a significant result among "
                "them is a hypothesis for a future confirmatory study, not a confirmed effect."]  # fmt: skip

    out += ["\n## Verification outcome\n"]
    if mismatches:
        out += [f"**{len(mismatches)} MISMATCH(ES) between recomputed and stored values:**", ""]
        out += [f"- {m}" for m in mismatches]
    else:
        out.append(f"All recomputed values agree with the stored `metrics.json` of all {len(runs)} runs "
                   "(tolerance 5e-5).")  # fmt: skip
    a.out.write_text("\n".join(out) + "\n")
    print("\n".join(out[-12:]))
    print(f"\nwrote {a.out}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    raise SystemExit(main())
