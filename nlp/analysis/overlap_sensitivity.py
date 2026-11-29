# ruff: noqa: E501  (research analysis script; long report strings)
"""POST-HOC sensitivity: does exact train/test utterance overlap carry the context result?

Independent recomputation. Imports nothing from ``missionstate``: splits are read as JSON lines and
every count, percentage and interval is computed here from the saved per-turn predictions of ONE
replay condition (default: A, the original as-run code and policy). No model calls; nothing is
modified.

The filtered subsets were chosen after the test results had been seen. They are a sensitivity
analysis, NOT a new independent test set, and the overlap itself is not evidence that any model
memorised anything: no system was trained on these data.

    .venv/bin/python analysis/overlap_sensitivity.py --out experiments/audit_phase2/overlap_sensitivity.json
"""

import argparse
import json
import random
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

SPLITS = Path("data/processed/final_v1/splits")
CONDITION = Path("experiments/runs_phase2_replays/A_asrun_code77ef1be_default")
SYSTEMS = ("P-LLM", "B2")
BOOTSTRAP_SEED = 20261128
BOOTSTRAP_REPLICATES = 20000


def turns(split: str) -> list[dict[str, Any]]:
    out = []
    for line in (SPLITS / f"{split}.jsonl").read_text().splitlines():
        if line.strip():
            out += json.loads(line)["turns"]
    return out


def half_up(value: float, places: int = 2) -> float:
    """Round half away from zero, the convention papers use.

    Python's built-in ``round`` is half-to-even, which turns the coreference no-overlap
    difference (exactly 3.125 pp) into 3.12 rather than the reported 3.13.
    """
    quantum = Decimal(1).scaleb(-places)
    return float(Decimal(repr(value)).quantize(quantum, rounding=ROUND_HALF_UP))


def pct(k: int, n: int) -> float:
    return half_up(100.0 * k / n) if n else float("nan")


def rate(rows: list[dict[str, Any]], key: str) -> dict[str, Any]:
    k = sum(bool(r[key]) for r in rows)
    return {"k": k, "n": len(rows), "pct": pct(k, len(rows))}


def paired_dialogue_bootstrap(
    by_dialogue: dict[str, list[tuple[bool, bool]]], replicates: int = BOOTSTRAP_REPLICATES
) -> list[float]:
    """Resample whole dialogues with replacement; difference in percentage points (a - b)."""
    rng = random.Random(BOOTSTRAP_SEED)
    ids = list(by_dialogue)
    diffs = []
    for _ in range(replicates):
        a = b = n = 0
        for _ in ids:
            for x, y in by_dialogue[ids[rng.randrange(len(ids))]]:
                a += x
                b += y
                n += 1
        diffs.append(100.0 * (a - b) / n if n else 0.0)
    diffs.sort()
    return diffs


def interval(diffs: list[float]) -> list[float]:
    lo = diffs[int(0.025 * len(diffs))]
    hi = diffs[int(0.975 * len(diffs))]
    return [half_up(lo), half_up(hi)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--condition", type=Path, default=CONDITION)
    a = ap.parse_args()

    train = {t["realization"]["utterance"] for t in turns("train")}
    dev_turns, test_turns = turns("dev"), turns("test")
    dev = {t["realization"]["utterance"] for t in dev_turns}
    test = {t["realization"]["utterance"] for t in test_turns}
    overlap_ids = {
        t["example_id"] for t in test_turns if t["realization"]["utterance"] in train
    }
    label = {t["example_id"]: t for t in test_turns}

    report: dict[str, Any] = {
        "condition": str(a.condition),
        "overlap": {
            "train_to_test": {
                "distinct_strings": len(train & test),
                "test_turns": len(overlap_ids),
                "test_turns_pct": pct(len(overlap_ids), len(test_turns)),
                "test_dialogues": len({i.split(".")[0] for i in overlap_ids}),
            },
            "train_to_dev": {
                "distinct_strings": len(train & dev),
                "dev_turns": sum(t["realization"]["utterance"] in train for t in dev_turns),
            },
            "dev_to_test": {
                "distinct_strings": len(dev & test),
                "test_turns": sum(t["realization"]["utterance"] in dev for t in test_turns),
            },
        },
    }
    report["overlap"]["train_to_test"]["gold_transition"] = {
        v: sum(1 for i in overlap_ids if label[i]["gold"]["transition"] == v)
        for v in ("COMMITTED", "NOT_APPLIED", "NO_CHANGE")
    }
    categories: dict[str, int] = {}
    for i in overlap_ids:
        for c in label[i]["annotations"]["categories"]:
            categories[c] = categories.get(c, 0) + 1
    report["overlap"]["train_to_test"]["categories"] = dict(
        sorted(categories.items(), key=lambda kv: -kv[1])
    )

    rows = {
        s: {
            r["example_id"]: r
            for r in map(json.loads, (a.condition / f"{s}_predictions.jsonl").read_text().splitlines())
        }
        for s in SYSTEMS
    }
    ids = sorted(rows["P-LLM"])
    if set(ids) != set(rows["B2"]) or set(ids) != set(label):
        raise SystemExit("prediction files and the split do not cover the same turns")

    coref = {i for i in ids if "coreference" in label[i]["annotations"]["categories"]}
    subsets = {
        "full_test": ids,
        "exact_overlap_with_train": sorted(overlap_ids),
        "no_exact_overlap_with_train": [i for i in ids if i not in overlap_ids],
        "coreference_full": sorted(coref),
        "coreference_overlap": sorted(coref & overlap_ids),
        "coreference_no_overlap": sorted(coref - overlap_ids),
    }
    report["subsets"] = {}
    for name, subset in subsets.items():
        entry: dict[str, Any] = {"n": len(subset)}
        for metric, filter_key, expected in (
            ("state_exact", None, None),
            ("unsafe_commits", "NOT_APPLIED", "COMMITTED"),
            ("false_rejections", "COMMITTED", None),
        ):
            pool = (
                subset
                if filter_key is None
                else [i for i in subset if label[i]["gold"]["transition"] == filter_key]
            )
            values = {}
            for s in SYSTEMS:
                if metric == "state_exact":
                    k = sum(bool(rows[s][i]["state_match"]) for i in pool)
                elif metric == "unsafe_commits":
                    k = sum(rows[s][i]["pred_transition"] == expected for i in pool)
                else:
                    k = sum(rows[s][i]["pred_transition"] != "COMMITTED" for i in pool)
                values[s] = {"k": k, "n": len(pool), "pct": pct(k, len(pool))}
            # Round the exact difference once; rounding each percentage first can shift the
            # result by 0.01 pp (e.g. +8.97 vs +8.98 on the coreference subset).
            exact = [
                100.0 * values[s]["k"] / values[s]["n"] if values[s]["n"] else float("nan")
                for s in SYSTEMS
            ]
            values["difference_pp"] = half_up(exact[0] - exact[1])
            entry[metric] = values
        report["subsets"][name] = entry

    report["bootstrap"] = {
        "replicates": BOOTSTRAP_REPLICATES,
        "seed": BOOTSTRAP_SEED,
        "unit": "whole test dialogues resampled with replacement",
        "note": "descriptive post-hoc percentile intervals; templates are not modelled",
        "endpoints": {},
    }
    for name in ("full_test", "no_exact_overlap_with_train", "coreference_full", "coreference_no_overlap"):
        by_dialogue: dict[str, list[tuple[bool, bool]]] = {}
        for i in subsets[name]:
            by_dialogue.setdefault(i.split(".")[0], []).append(
                (bool(rows["P-LLM"][i]["state_match"]), bool(rows["B2"][i]["state_match"]))
            )
        diffs = paired_dialogue_bootstrap(by_dialogue)
        report["bootstrap"]["endpoints"][name] = {
            "observed_difference_pp": report["subsets"][name]["state_exact"]["difference_pp"],
            "dialogues_resampled": len(by_dialogue),
            "ci95_pp": interval(diffs),
        }

    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2))
    o = report["overlap"]["train_to_test"]
    print(f"train->test overlap: {o['distinct_strings']} strings, {o['test_turns']} test turns "
          f"({o['test_turns_pct']}%), {o['test_dialogues']} dialogues, {o['gold_transition']}")
    print(f"train->dev: {report['overlap']['train_to_dev']}, dev->test: {report['overlap']['dev_to_test']}")
    for name, entry in report["subsets"].items():
        s = entry["state_exact"]
        print(f"  {name:30} n={entry['n']:5} state exact P-LLM {s['P-LLM']['k']}/{s['P-LLM']['n']} "
              f"({s['P-LLM']['pct']}%)  B2 {s['B2']['k']}/{s['B2']['n']} ({s['B2']['pct']}%)  "
              f"diff {s['difference_pp']:+.2f} pp")
    for name, e in report["bootstrap"]["endpoints"].items():
        print(f"  bootstrap {name:30} {e['observed_difference_pp']:+.2f} pp  95% {e['ci95_pp']}")


if __name__ == "__main__":
    main()
