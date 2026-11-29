# ruff: noqa: E501  (research analysis script; long report strings)
"""What the two planned human studies could and could not establish, at their designed sizes.

Pure arithmetic on the planned designs. **No human data exists**; nothing here is a result, and no
number here may be reported as an outcome of either study. The point is to decide, before anyone
spends days annotating, whether each study is large enough to answer the question asked of it.

Two separate studies, never pooled:
  (1) AERIS-Independent-150: 150 human-written, human-labelled turns (evaluates the SYSTEM).
  (2) final_v1 human audit: 960 sampled benchmark turns (evaluates the BENCHMARK).

    .venv/bin/python analysis/human_study_precision.py --out experiments/audit_phase2/human_study_precision.json
"""

import argparse
import json
import math
from pathlib import Path
from typing import Any

# Study 1: phenomenon quotas from docs/INDEPENDENT_DATASET_PROTOCOL.md
INDEPENDENT_150 = {
    "pronoun_coreference": 25, "ellipsis": 15, "follow_up_modification": 25, "removal": 12,
    "override": 12, "ambiguous_reference": 15, "pending_clarification_answer": 12,
    "conflict": 15, "unsupported_request": 10, "valid_no_op": 9,
}  # fmt: skip
# Study 2: docs/HUMAN_AUDIT_PROTOCOL.md section 2
AUDIT_CELLS, AUDIT_PER_CELL, AUDIT_SHARED, AUDIT_REPEATS = 48, 20, 240, 96


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(centre - half, 4), round(centre + half, 4))


def mcnemar_exact(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2**n)


def smallest_significant_split(discordant: int, alpha: float = 0.05) -> int | None:
    """Largest minority count among ``discordant`` disagreeing pairs that still gives p < alpha."""
    for minority in range(discordant // 2, -1, -1):
        if mcnemar_exact(discordant - minority, minority) < alpha:
            return minority
    return None


def detectable_discordance(alpha: float = 0.05) -> dict[str, Any]:
    """Fewest disagreeing pairs that can ever reach significance, and the split needed."""
    out = {}
    for discordant in range(1, 41):
        minority = smallest_significant_split(discordant, alpha)
        if minority is not None:
            out[str(discordant)] = {
                "max_minority_for_p<0.05": minority,
                "example_split": f"{discordant - minority}/{minority}",
                "p": round(mcnemar_exact(discordant - minority, minority), 5),
            }
    first = min(int(k) for k in out)
    return {"minimum_discordant_pairs_that_can_reach_significance": first, "by_discordant_total": out}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    report: dict[str, Any] = {
        "status": "NO HUMAN DATA EXISTS. These are design calculations, not results.",
        "studies_are_separate": "Study 1 evaluates the system on human language; study 2 evaluates "
        "the synthetic benchmark's labels. They answer different questions and must never be pooled.",
    }

    # --- study 1 -------------------------------------------------------------------------
    cells = {}
    for name, n in INDEPENDENT_150.items():
        widths = {}
        for observed in (0.3, 0.5, 0.7, 0.9):
            k = round(observed * n)
            lo, hi = wilson(k, n)
            widths[f"observed_{observed}"] = {
                "k_of_n": f"{k}/{n}",
                "wilson95": [lo, hi],
                "half_width_pp": round(100 * (hi - lo) / 2, 1),
            }
        cells[name] = {"planned_turns": n, "precision": widths}
    report["study_1_independent_150"] = {
        "planned_turns": sum(INDEPENDENT_150.values()),
        "per_phenomenon": cells,
        "paired_system_comparison": detectable_discordance(),
        "reading": [
            "At 25 turns, a per-phenomenon accuracy is known only to about +/-19 percentage points. "
            "The set can show that a system fails on human wording; it cannot rank two systems "
            "within a phenomenon.",
            "A paired P-LLM/B2 comparison on 150 turns needs at least 6 disagreeing turns, all one "
            "way, before any exact McNemar p can fall below 0.05.",
            "Its real value is qualitative: whether human operators phrase revisions in ways the "
            "105 templates never produced, and whether the system commits anything unsafe on them.",
        ],
    }

    # --- study 2 -------------------------------------------------------------------------
    per_cell_miss = {
        f"true_cell_defect_rate_{p}": {
            "p_observe_at_least_one_in_20": round(1 - (1 - p) ** AUDIT_PER_CELL, 3),
            "p_cell_shows_nothing": round((1 - p) ** AUDIT_PER_CELL, 3),
        }
        for p in (0.01, 0.02, 0.05, 0.10, 0.20)
    }
    overall = {
        f"observed_defect_rate_{r}": {
            "k_of_n": f"{round(r * AUDIT_CELLS * AUDIT_PER_CELL)}/{AUDIT_CELLS * AUDIT_PER_CELL}",
            "wilson95": wilson(round(r * AUDIT_CELLS * AUDIT_PER_CELL), AUDIT_CELLS * AUDIT_PER_CELL),
        }
        for r in (0.01, 0.05, 0.10, 0.25)
    }
    kappa_precision = {
        f"observed_agreement_{a_}": {
            "shared_items": AUDIT_SHARED,
            "wilson95_on_raw_agreement": wilson(round(a_ * AUDIT_SHARED), AUDIT_SHARED),
        }
        for a_ in (0.7, 0.8, 0.9)
    }
    report["study_2_benchmark_audit_960"] = {
        "sampled_turns": AUDIT_CELLS * AUDIT_PER_CELL,
        "cells": AUDIT_CELLS,
        "turns_per_cell": AUDIT_PER_CELL,
        "double_annotated_for_agreement": AUDIT_SHARED,
        "blind_repeats_for_self_consistency": AUDIT_REPEATS,
        "coverage": {
            "sampled_share_of_7856_turns": round(AUDIT_CELLS * AUDIT_PER_CELL / 7856, 4),
            "per_cell_sensitivity": per_cell_miss,
            "overall_rate_precision": overall,
            "agreement_precision": kappa_precision,
        },
        "reading": [
            "960 of 7,856 turns is 12.2% of the benchmark.",
            "A 20-turn cell misses a 5% defect rate about a third of the time, so 'no defect found "
            "in this family' is weak evidence for that family.",
            "The pooled rate is precise: an observed 5% lands within roughly +/-1.5 percentage "
            "points, which is enough to say whether the benchmark is broadly sound.",
            "240 double-annotated items give raw agreement to about +/-5 points, enough to "
            "distinguish good agreement from poor, not to compare two kappa values closely.",
            "This study cannot validate the SYSTEM. It can only tell whether the benchmark's "
            "utterances and labels mean what the generator intended.",
        ],
    }

    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2))
    s1 = report["study_1_independent_150"]
    print("STUDY 1  AERIS-Independent-150 (system, human language) - NOT COLLECTED")
    print(f"  planned turns: {s1['planned_turns']}")
    for name, cell in s1["per_phenomenon"].items():
        hw = cell["precision"]["observed_0.5"]["half_width_pp"]
        print(f"    {name:30} n={cell['planned_turns']:3}  accuracy known to about +/-{hw} pp at 50%")
    print(f"  paired comparison needs >= {s1['paired_system_comparison']['minimum_discordant_pairs_that_can_reach_significance']} disagreeing turns, all one way, for p<0.05")
    s2 = report["study_2_benchmark_audit_960"]
    print("STUDY 2  final_v1 human audit (benchmark labels) - NOT COLLECTED")
    print(f"  {s2['sampled_turns']} turns = {100 * s2['coverage']['sampled_share_of_7856_turns']:.1f}% of the benchmark; {s2['double_annotated_for_agreement']} double-annotated")
    for p, v in s2["coverage"]["per_cell_sensitivity"].items():
        print(f"    {p:28} a 20-turn cell shows nothing {100 * v['p_cell_shows_nothing']:.0f}% of the time")
    print("  (no number above is an outcome; neither study has been run)")


if __name__ == "__main__":
    main()
