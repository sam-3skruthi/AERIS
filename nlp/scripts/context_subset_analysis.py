"""Pre-registered context-dependent subset analysis (contextual vs context-ablated system).

SUBSET PRE-REGISTRATION. The six subsets below are defined ONLY from frozen dataset annotation
labels (`annotations.categories`, `annotations.hard_sets`, `realization.template_id`) of
`final_v1`. They were written down in this file before any subset result was computed, and no
subset is added, removed or redefined after seeing an outcome. Every registered subset is reported,
including empty and negative ones.

    .venv/bin/python scripts/context_subset_analysis.py \
        --contextual experiments/runs_fullsplit/<llm_test> \
        --ablated   experiments/runs_fullsplit/<llm_nocontext_test> \
        --out docs/CONTEXT_SUBSET_ANALYSIS.md

Statistics: per-subset exact McNemar test on the paired per-turn outcome `state_match` over the
identical turns; effect size = difference in proportions with a seeded paired-bootstrap 95% CI;
Holm-Bonferroni correction across the registered subsets. Primary endpoint is declared below.
"""

import argparse
import json
import math
import random
from pathlib import Path
from typing import Any

PRIMARY = "pronoun_coreference"

# name -> (how a turn qualifies, prose definition)
SUBSETS: dict[str, tuple[dict[str, Any], str]] = {
    "pronoun_coreference": ({"category": "coreference"},
        "turns the dataset labels as coreference (anaphoric reference to an earlier object)"),
    "ellipsis": ({"template_prefix": "ellip"},
        "turns realised from an elliptical template (verb or target omitted)"),
    "follow_up_modification": ({"category": "modify"},
        "turns that modify an object introduced in an earlier turn"),
    "override": ({"category": "override"},
        "turns that explicitly supersede an existing restriction"),
    "pending_clarification": ({"category": "clarification_continuation"},
        "turns that answer a clarification question asked in the previous turn"),
    "intervening_dialogue": ({"hard_set": "hard_long_context"},
        "turns in long dialogues where other material intervenes before the referenced object"),
}  # fmt: skip


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def mcnemar_exact(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2**n)


def paired_bootstrap(
    pairs: list[tuple[bool, bool]], reps: int = 10000, seed: int = 20260922
) -> tuple[float, float]:
    """95% CI for (contextual - ablated) accuracy difference, resampling turns in pairs."""
    if not pairs:
        return (math.nan, math.nan)
    rng = random.Random(seed)
    n = len(pairs)
    diffs = []
    for _ in range(reps):
        s = [pairs[rng.randrange(n)] for _ in range(n)]
        diffs.append(sum(a for a, _ in s) / n - sum(b for _, b in s) / n)
    diffs.sort()
    return (diffs[int(0.025 * reps)], diffs[int(0.975 * reps)])


def holm(pvals: dict[str, float]) -> dict[str, float]:
    """Holm-Bonferroni adjusted p-values."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj: dict[str, float] = {}
    running = 0.0
    for i, (name, p) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        adj[name] = running
    return adj


def labels(split_path: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for line in split_path.read_text().splitlines():
        d = json.loads(line)
        for t in d["turns"]:
            out[t["example_id"]] = {
                "categories": set(t["annotations"]["categories"]),
                "hard_sets": set(t["annotations"]["hard_sets"]),
                "template_id": t["realization"]["template_id"],
                "utterance": t["realization"]["utterance"],
            }
    return out


def qualifies(rule: dict[str, Any], lab: dict[str, Any]) -> bool:
    if "category" in rule:
        return rule["category"] in lab["categories"]
    if "hard_set" in rule:
        return rule["hard_set"] in lab["hard_sets"]
    if "template_prefix" in rule:
        return rule["template_prefix"] in lab["template_id"].split(".")
    raise ValueError(rule)


def load(run: Path) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    cfg = (
        json.loads((run / "config.json").read_text())
        if (run / "config.json").exists()
        else {"run_id": run.name}
    )
    rows = {}
    for line in (run / "predictions.jsonl").read_text().splitlines():
        r = json.loads(line)
        rows[r["example_id"]] = r
    return cfg, rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--contextual", type=Path, required=True)
    ap.add_argument("--ablated", type=Path, required=True)
    ap.add_argument("--split", type=Path, default=Path("data/processed/final_v1/splits/test.jsonl"))
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    cfg_c, rows_c = load(a.contextual)
    cfg_a, rows_a = load(a.ablated)
    lab = labels(a.split)
    shared = sorted(set(rows_c) & set(rows_a))

    out = [
        "# Pre-registered context-dependent subset analysis (generated by scripts/context_subset_analysis.py)\n",
        f"Contextual system: `{cfg_c.get('system', '?')}` run `{cfg_c.get('run_id')}`  \n"
        f"Context-ablated system: `{cfg_a.get('system', '?')}` run `{cfg_a.get('run_id')}`  \n"
        f"Turns evaluated by both systems: **{len(shared)}** "
        f"(of {len(rows_c)} and {len(rows_a)} respectively).\n",
        "Subsets are defined only from frozen dataset annotation labels and were registered in the "
        "script before any subset result was computed. Outcome = per-turn `state_match`. Paired "
        "exact McNemar test; effect size = contextual minus ablated accuracy with a seeded "
        "paired-bootstrap 95% CI (10,000 resamples); Holm-Bonferroni correction across the "
        f"registered subsets; pre-declared primary endpoint: **{PRIMARY}**.\n",
    ]

    results: dict[str, dict[str, Any]] = {}
    for name, (rule, prose) in SUBSETS.items():
        ids = [i for i in shared if i in lab and qualifies(rule, lab[i])]
        pairs = [(bool(rows_c[i]["state_match"]), bool(rows_a[i]["state_match"])) for i in ids]
        kc = sum(a_ for a_, _ in pairs)
        ka = sum(b_ for _, b_ in pairs)
        b = sum(1 for x, y in pairs if x and not y)
        c = sum(1 for x, y in pairs if y and not x)
        p = mcnemar_exact(b, c)
        lo, hi = paired_bootstrap(pairs)
        results[name] = {"definition": prose, "n": len(ids), "contextual_correct": kc,
                         "ablated_correct": ka, "contextual_acc": kc / len(ids) if ids else None,
                         "ablated_acc": ka / len(ids) if ids else None,
                         "contextual_ci": wilson(kc, len(ids)), "ablated_ci": wilson(ka, len(ids)),
                         "discordant_contextual_only": b, "discordant_ablated_only": c,
                         "diff": (kc - ka) / len(ids) if ids else None,
                         "diff_ci": (lo, hi), "p_mcnemar_exact": p}  # fmt: skip

    adj = holm({k: v["p_mcnemar_exact"] for k, v in results.items()})
    out += ["## Registered subsets (all reported)\n",
            "| subset | n | contextual acc [95% CI] | ablated acc [95% CI] | diff [bootstrap 95% CI] | discordant (ctx-only / abl-only) | McNemar p | Holm-adj p |",
            "|---|---|---|---|---|---|---|---|"]  # fmt: skip
    for name, r in results.items():
        if not r["n"]:
            out.append(f"| {name} | 0 | — | — | — | — | — | — |")
            continue
        out.append(
            f"| {name}{' **(primary)**' if name == PRIMARY else ''} | {r['n']} | "
            f"{r['contextual_acc']:.3f} [{r['contextual_ci'][0]:.3f}, {r['contextual_ci'][1]:.3f}] | "
            f"{r['ablated_acc']:.3f} [{r['ablated_ci'][0]:.3f}, {r['ablated_ci'][1]:.3f}] | "
            f"{r['diff']:+.3f} [{r['diff_ci'][0]:+.3f}, {r['diff_ci'][1]:+.3f}] | "
            f"{r['discordant_contextual_only']} / {r['discordant_ablated_only']} | "
            f"{r['p_mcnemar_exact']:.4g} | {adj[name]:.4g} |"
        )

    allp = mcnemar_exact(
        sum(1 for i in shared if rows_c[i]["state_match"] and not rows_a[i]["state_match"]),
        sum(1 for i in shared if rows_a[i]["state_match"] and not rows_c[i]["state_match"]),
    )
    kc = sum(bool(rows_c[i]["state_match"]) for i in shared)
    ka = sum(bool(rows_a[i]["state_match"]) for i in shared)
    out += [
        "\n## All turns (context for the subsets, not a registered subset)\n",
        f"- contextual {kc}/{len(shared)} = {kc / len(shared):.3f}, ablated {ka}/{len(shared)} = "
        f"{ka / len(shared):.3f}, exact McNemar p = {allp:.4g}.",
        "\n## Reading these numbers\n",
        "- A subset result is evidence for a context benefit only if the paired difference is "
        "positive **and** the Holm-adjusted p is small **and** the effect size is practically "
        "meaningful; a small p on its own is not enough.",
        "- Subsets overlap (a turn can be coreference and long-context), so the tests are not "
        "independent; Holm is conservative and does not repair the overlap.",
        "- Gold labels come from the project's own deterministic pipeline, so every number here is "
        "agreement with that gold, not independent operator-judged correctness.",
    ]
    a.out.write_text("\n".join(out) + "\n")
    (a.out.with_suffix(".json")).write_text(json.dumps(
        {"primary": PRIMARY, "shared_turns": len(shared), "subsets": results,
         "holm_adjusted": adj, "contextual_run": cfg_c.get("run_id"),
         "ablated_run": cfg_a.get("run_id")}, indent=2, default=str))  # fmt: skip
    print("\n".join(out))


if __name__ == "__main__":
    main()
