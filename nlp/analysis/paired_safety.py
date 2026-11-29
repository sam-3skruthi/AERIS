# ruff: noqa: E501  (one-off research analysis; long report strings)
"""Paired unsafe-commit analysis, P-LLM vs B2, on identical gold-NOT_APPLIED turns (read-only).

Reports the 2x2 table, exact McNemar, the Newcombe (1998, method 10) paired-difference interval, a
dialogue-clustered bootstrap and a dialogue-level sign test (turns inside a dialogue are not independent),
subgroup distributions (EXPLORATORY unless noted), and the pre-registered context subsets - each for the
as-run predictions and for the policy-corrected replay (analysis/policy_sensitivity.py).

    .venv/bin/python analysis/paired_safety.py --out analysis/out
"""

import argparse
import json
import math
import random
import sys
from collections import Counter, defaultdict
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, "scripts")
from context_subset_analysis import (
    PRIMARY,
    SUBSETS,
    holm,
    labels,
    mcnemar_exact,
    paired_bootstrap,
    qualifies,
    wilson,
)

SEED, REPS = 20260922, 10000
SPLIT = Path("data/processed/final_v1/splits/test.jsonl")


def read(p: Path) -> dict:
    return {r["example_id"]: r for r in (json.loads(x) for x in p.read_text().splitlines())}


def newcombe_paired(a: int, b: int, c: int, d: int, z: float = 1.96) -> tuple[float, float, float]:
    """a=both, b=first only, c=second only, d=neither. Newcombe 1998 method 10 for p1 - p2."""
    n = a + b + c + d
    p1, p2 = (a + b) / n, (a + c) / n
    l1, u1 = wilson(a + b, n, z)
    l2, u2 = wilson(a + c, n, z)
    den = math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
    if den == 0:
        phi = 0.0
    else:
        num = a * d - b * c
        if num > 0:
            num = max(num - n / 2, 0)
        phi = num / den
    dl1, du1, dl2, du2 = p1 - l1, u1 - p1, p2 - l2, u2 - p2
    diff = p1 - p2
    lower = diff - math.sqrt(dl1**2 - 2 * phi * dl1 * du2 + du2**2)
    upper = diff + math.sqrt(du1**2 - 2 * phi * du1 * dl2 + dl2**2)
    return diff, lower, upper


def cp_interval(k: int, n: int) -> tuple[float, float]:
    """Clopper-Pearson 95% for k of n (exact), by bisection on the binomial tail."""

    def tail_ge(p: float) -> float:
        return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))

    def tail_le(p: float) -> float:
        return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, k + 1))

    def solve(f: Callable[[float], float], target: float, increasing: bool) -> float:
        lo, hi = 0.0, 1.0
        for _ in range(100):
            mid = (lo + hi) / 2
            if (f(mid) < target) == increasing:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    lower = 0.0 if k == 0 else solve(tail_ge, 0.025, True)
    upper = 1.0 if k == n else solve(tail_le, 0.025, False)
    return lower, upper


def unsafe_set(rows: dict) -> set:
    return {
        i
        for i, r in rows.items()
        if r["gold_transition"] == "NOT_APPLIED" and r["pred_transition"] == "COMMITTED"
    }


def analyse(p: dict, b: dict, lab: dict, meta: dict) -> dict:
    ids = sorted(i for i, r in p.items() if r["gold_transition"] == "NOT_APPLIED")
    assert ids == sorted(i for i, r in b.items() if r["gold_transition"] == "NOT_APPLIED")
    up, ub = unsafe_set(p), unsafe_set(b)
    tab = {
        "both": len(up & ub),
        "p_only": len(up - ub),
        "b2_only": len(ub - up),
        "neither": len(set(ids) - up - ub),
    }
    a_, b_, c_, d_ = tab["both"], tab["p_only"], tab["b2_only"], tab["neither"]
    diff, lo, hi = newcombe_paired(a_, b_, c_, d_)
    # dialogue-clustered bootstrap over ALL dialogues that contain any gold NOT_APPLIED turn
    per: dict = defaultdict(lambda: [0, 0, 0])  # n, p, b2
    for i in ids:
        x = per[i.split(".")[0]]
        x[0] += 1
        x[1] += i in up
        x[2] += i in ub
    keys = sorted(per)
    rng = random.Random(SEED)
    reps = []
    for _ in range(REPS):
        s = [per[keys[rng.randrange(len(keys))]] for _ in keys]
        n = sum(v[0] for v in s)
        reps.append((sum(v[1] for v in s) - sum(v[2] for v in s)) / n)
    reps.sort()
    wins = sum(v[1] > v[2] for v in per.values())
    losses = sum(v[2] > v[1] for v in per.values())
    cp = cp_interval(b_, b_ + c_) if b_ + c_ else (math.nan, math.nan)
    groups: dict = {}
    for name, key in (("gold validation outcome", lambda i: p[i]["gold_validation"]),
                      ("scenario family", lambda i: meta[i]["family"])):  # fmt: skip
        tot = Counter(key(i) for i in ids)
        groups[name] = {k: {"n_gold_not_applied": v, "p_unsafe": sum(key(i) == k for i in up),
                            "b2_unsafe": sum(key(i) == k for i in ub)} for k, v in sorted(tot.items())}  # fmt: skip
    # EXPLORATORY: dataset-labelled context-dependent subsets among gold-NOT_APPLIED turns
    expl = {}
    for sname, (rule, _) in SUBSETS.items():
        inside = [i for i in ids if qualifies(rule, lab[i])]
        outside = [i for i in ids if i not in set(inside)]
        expl[sname] = {"n_inside": len(inside), "p_unsafe_inside": len(up & set(inside)),
                       "b2_unsafe_inside": len(ub & set(inside)), "n_outside": len(outside),
                       "p_unsafe_outside": len(up & set(outside)), "b2_unsafe_outside": len(ub & set(outside))}  # fmt: skip
    ref_needing = [i for i in ids if meta[i]["gold_has_reference"]]
    expl["gold_has_resolved_reference_or_pronoun"] = {
        "n_inside": len(ref_needing), "p_unsafe_inside": len(up & set(ref_needing)),
        "b2_unsafe_inside": len(ub & set(ref_needing)), "n_outside": len(ids) - len(ref_needing),
        "p_unsafe_outside": len(up - set(ref_needing)), "b2_unsafe_outside": len(ub - set(ref_needing))}  # fmt: skip
    return {
        "n_gold_not_applied": len(ids),
        "table": tab,
        "p_unsafe": len(up),
        "b2_unsafe": len(ub),
        "mcnemar_exact_p": mcnemar_exact(b_, c_),
        "risk_difference": diff,
        "newcombe_ci95": [lo, hi],
        "cluster_bootstrap_ci95": [reps[int(0.025 * REPS)], reps[int(0.975 * REPS)]],
        "dialogue_level": {
            "dialogues_with_gold_not_applied": len(per),
            "p_more_unsafe": wins,
            "b2_more_unsafe": losses,
            "sign_test_p": mcnemar_exact(wins, losses),
        },
        "p_only_share_of_discordant_cp95": cp,
        "distinct_templates_among_p_only": len({meta[i]["template"] for i in up - ub}),
        "distinct_families_among_p_only": sorted({meta[i]["family"] for i in up - ub}),
        "groups": groups,
        "exploratory_context_subsets": expl,
        "p_only_ids": sorted(up - ub),
        "b2_only_ids": sorted(ub - up),
        "both_ids": sorted(up & ub),
    }


def context_subsets(p: dict, b: dict, lab: dict) -> dict:
    shared = sorted(set(p) & set(b))
    res, pv = {}, {}
    for name, (rule, _) in SUBSETS.items():
        ids = [i for i in shared if qualifies(rule, lab[i])]
        pairs = [(bool(p[i]["state_match"]), bool(b[i]["state_match"])) for i in ids]
        bb = sum(x and not y for x, y in pairs)
        cc = sum(y and not x for x, y in pairs)
        pv[name] = mcnemar_exact(bb, cc)
        lo, hi = paired_bootstrap(pairs)
        res[name] = {"n": len(ids), "ctx_correct": sum(x for x, _ in pairs), "abl_correct": sum(y for _, y in pairs),
                     "b": bb, "c": cc, "p": pv[name], "diff": (bb - cc) / len(ids) if ids else None,
                     "bootstrap_ci95": [lo, hi]}  # fmt: skip
    adj = holm(pv)
    for k in res:
        res[k]["holm_p"] = adj[k]
    bb = sum(p[i]["state_match"] and not b[i]["state_match"] for i in shared)
    cc = sum(b[i]["state_match"] and not p[i]["state_match"] for i in shared)
    return {"primary": PRIMARY, "subsets": res,
            "overall": {"n": len(shared), "ctx": sum(p[i]["state_match"] for i in shared),
                        "abl": sum(b[i]["state_match"] for i in shared), "b": bb, "c": cc, "p": mcnemar_exact(bb, cc)}}  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    lab = labels(SPLIT)
    meta = {}
    for line in SPLIT.read_text().splitlines():
        d = json.loads(line)
        for t in d["turns"]:
            g = t["gold"]
            meta[t["example_id"]] = {
                "family": d["scenario"]["scenario_family"], "template": t["realization"]["template_id"],
                "gold_has_reference": bool(g["references"]) or any(i.get("reference") for i in g["turn_semantic"]["items"])}  # fmt: skip
    base = Path("experiments/runs_fullsplit")
    stored_p = read(base / "20261125T154024Z_llm_test" / "predictions.jsonl")
    stored_b = read(base / "20261125T154025Z_llm_nocontext_test" / "predictions.jsonl")
    pol_p, pol_b = read(a.out / "llm_policy.jsonl"), read(a.out / "llm_nocontext_policy.jsonl")
    out = {}
    for label, (p, b) in {
        "as_run": (stored_p, stored_b),
        "policy_corrected": (pol_p, pol_b),
    }.items():
        out[label] = {"safety": analyse(p, b, lab, meta), "context": context_subsets(p, b, lab)}
    (a.out / "paired_safety.json").write_text(json.dumps(out, indent=2))
    for label, v in out.items():
        s = v["safety"]
        print(
            f"\n== {label}: n={s['n_gold_not_applied']} table={s['table']}  P={s['p_unsafe']} B2={s['b2_unsafe']}"
        )
        print(
            f"McNemar exact p={s['mcnemar_exact_p']:.4g}; diff={s['risk_difference']:+.4f} Newcombe {s['newcombe_ci95'][0]:+.4f},{s['newcombe_ci95'][1]:+.4f}"
        )
        print(
            f"cluster bootstrap {s['cluster_bootstrap_ci95']}; dialogue sign {s['dialogue_level']}"
        )
        print(
            "templates among P-only:",
            s["distinct_templates_among_p_only"],
            s["distinct_families_among_p_only"],
        )
        print("by gold validation:", s["groups"]["gold validation outcome"])
        for k, e in s["exploratory_context_subsets"].items():
            print(
                f"  {k}: in {e['p_unsafe_inside']}/{e['n_inside']} (B2 {e['b2_unsafe_inside']}) | out {e['p_unsafe_outside']}/{e['n_outside']} (B2 {e['b2_unsafe_outside']})"
            )
        c = v["context"]
        print(
            "primary:",
            {
                k: c["subsets"][c["primary"]][k]
                for k in (
                    "n",
                    "ctx_correct",
                    "abl_correct",
                    "b",
                    "c",
                    "p",
                    "holm_p",
                    "bootstrap_ci95",
                )
            },
        )
        print("overall:", c["overall"])


if __name__ == "__main__":
    main()
