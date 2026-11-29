# ruff: noqa: E501  (research audit script; long report strings)
"""Provenance statistics of the AERIS benchmark ``final_v1``, recomputed from the raw JSON lines.

The statistics deliberately import nothing from ``missionstate``. Read-only. Exits non-zero if any
integrity check fails.

Run from nlp/:  .venv/bin/python analysis/audit_benchmark_provenance.py --out <file.json>
"""

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path("data/processed/final_v1")
SPLITS = ("train", "dev", "test")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    manifest = json.loads((ROOT / "manifest.json").read_text())
    combined = jsonl(ROOT / "dialogues.jsonl")
    by_split = {s: jsonl(ROOT / "splits" / f"{s}.jsonl") for s in SPLITS}
    problems: list[str] = []

    ids = [d["dialogue_id"] for rows in by_split.values() for d in rows]
    if len(ids) != len(set(ids)):
        problems.append("a dialogue id occurs in more than one place across splits")
    if {d["dialogue_id"]: d for d in combined} != {
        d["dialogue_id"]: d for rows in by_split.values() for d in rows
    }:
        problems.append("dialogues.jsonl and the split files disagree")

    report: dict[str, Any] = {"files_sha256": {}, "splits": {}}
    for name in ["manifest.json", "dialogues.jsonl", *(f"splits/{s}.jsonl" for s in SPLITS)]:
        report["files_sha256"][name] = sha(ROOT / name)

    utterances: dict[str, set[str]] = {}
    example_ids: list[str] = []
    for split, rows in by_split.items():
        turns = [t for d in rows for t in d["turns"]]
        example_ids += [t["example_id"] for t in turns]
        for d in rows:
            if [t["turn_id"] for t in d["turns"]] != list(range(1, len(d["turns"]) + 1)):
                problems.append(f"{d['dialogue_id']}: turn ids are not 1..n")
            if any(t["policy"] != d["scenario"]["policy"] for t in d["turns"]):
                problems.append(f"{d['dialogue_id']}: turn policy differs from scenario policy")
        policies = Counter(d["scenario"]["policy"]["priority_policy"] for d in rows)
        strict = [d for d in rows if d["scenario"]["policy"]["priority_policy"] == "strict"]
        utterances[split] = {t["realization"]["utterance"] for t in turns}
        lengths = sorted(len(d["turns"]) for d in rows)
        report["splits"][split] = {
            "dialogues": len(rows),
            "turns": len(turns),
            "turns_per_dialogue_min_median_max": [lengths[0], lengths[len(lengths) // 2], lengths[-1]],
            "unique_utterances": len(utterances[split]),
            "repeated_utterance_turns": len(turns) - len(utterances[split]),
            "templates": len({t["realization"]["template_id"] for t in turns}),
            "transition": dict(Counter(t["gold"]["transition"] for t in turns)),
            "validation": dict(Counter(t["gold"]["resolution"] for t in turns)),
            "conflict_types": dict(Counter(c for t in turns for c in t["gold"]["conflict_types"])),
            "families": dict(Counter(d["scenario"]["scenario_family"] for d in rows)),
            "dialogue_policy": dict(policies),
            "strict_dialogue_ids": sorted(d["dialogue_id"] for d in strict),
            "strict_turns": sum(len(d["turns"]) for d in strict),
            "strict_families": dict(Counter(d["scenario"]["scenario_family"] for d in strict)),
            "missing_utterances": sum(not t["realization"]["utterance"].strip() for t in turns),
        }
    if len(example_ids) != len(set(example_ids)):
        problems.append("duplicate example ids")

    def overlap(x: str, y: str) -> int:
        return len(utterances[x] & utterances[y])

    report["test_turns_repeating_a_train_utterance_verbatim"] = sum(
        t["realization"]["utterance"] in utterances["train"]
        for d in by_split["test"] for t in d["turns"]
    )  # fmt: skip
    report["verbatim_utterance_overlap"] = {
        "train_dev": overlap("train", "dev"),
        "train_test": overlap("train", "test"),
        "dev_test": overlap("dev", "test"),
    }
    total_d = sum(v["dialogues"] for v in report["splits"].values())
    total_t = sum(v["turns"] for v in report["splits"].values())
    if (total_d, total_t) != (manifest["dialogues"], manifest["turns"]):
        problems.append("manifest totals differ from the files")
    if {s: report["splits"][s]["dialogues"] for s in SPLITS} != manifest["split_counts"]:
        problems.append("manifest split counts differ from the files")
    report["totals"] = {"dialogues": total_d, "turns": total_t}
    report["manifest_top_level_policy"] = manifest["policy"]["priority_policy"]
    report["master_seed"] = manifest["master_seed"]
    report["generator_version"] = manifest["generator_version"]

    runs = {}
    for cfg in sorted(Path("experiments").glob("runs*/*/config.json")):
        recorded = (json.loads(cfg.read_text()).get("dataset") or {}) if cfg.stat().st_size else {}
        split_hash = recorded.get("split_sha256")
        if split_hash:
            split = re.sub(r".*_(train|dev|test)$", r"\1", cfg.parent.name)
            runs[str(cfg.parent)] = split_hash == report["files_sha256"][f"splits/{split}.jsonl"]
    report["runs_split_hash_matches_current_files"] = runs
    if not all(runs.values()):
        problems.append("a run recorded a split hash that differs from the current file")
    report["problems"] = problems
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2))
    print(json.dumps({k: v for k, v in report.items() if k not in ("splits", "runs_split_hash_matches_current_files")}, indent=2))
    for s, v in report["splits"].items():
        print(s, {k: x for k, x in v.items() if k not in ("families", "strict_dialogue_ids")})
    print("runs with a recorded split hash:", len(runs), "matching:", sum(runs.values()))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
