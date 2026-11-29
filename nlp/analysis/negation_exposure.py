# ruff: noqa: E501  (one-off research analysis; long report strings)
"""Which saved model readings carry a negated phrase in `action`, and what did the evaluated code do with them? (read-only)
    .venv/bin/python analysis/negation_exposure.py
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from missionstate.context.vocabulary import UnsupportedError, canonical_action, change_verb

NEG = re.compile(r"^\s*(do not|don'?t|do n't|never|no |not |must not|mustn'?t|cannot|can'?t|should not|shouldn'?t|stop |avoid\b|stay out|keep out|stay away|keep away)")


def mapped(fn: object, raw: str) -> str | None:
    try:
        v = fn(raw)  # type: ignore[operator]
    except UnsupportedError:
        return None
    return None if v is None else v.value


def main() -> None:
    hits, scanned, unreadable = [], Counter(), Counter()
    for path in sorted(Path("experiments").glob("**/predictions.jsonl")):
        if "runs_b1" in str(path):
            continue  # whole-state output: never passes through canonical_action
        run = str(path.parent)
        for line in path.read_text().splitlines():
            r = json.loads(line)
            if not r.get("raw_output"):
                continue
            try:
                obj = json.loads(r["raw_output"])
                items = obj["items"]
                assert isinstance(items, list)
            except (json.JSONDecodeError, KeyError, TypeError, AssertionError):
                unreadable[run] += 1
                continue
            scanned[run] += 1
            for it in items:
                a = (it.get("action") or "") if isinstance(it, dict) else ""
                if not NEG.match(a.lower()):
                    continue
                verb = mapped(change_verb, a)
                guarded = it.get("constraint") is not None or (bool(it.get("negated")) and verb is None)
                hits.append({"run": run, "example_id": r["example_id"], "utterance": r["utterance"], "action": a,
                             "negated": bool(it.get("negated")), "constraint": it.get("constraint"),
                             "routed_to_constraint_path": guarded, "task_action_if_unguarded": mapped(canonical_action, a),
                             "change_verb": verb, "pred_transition": r["pred_transition"], "pred_validation": r["pred_validation"],
                             "gold_transition": r["gold_transition"], "state_match": r["state_match"]})  # fmt: skip
    Path("analysis/out/negation_exposure.json").write_text(json.dumps(
        {"readings_scanned": scanned, "unreadable": unreadable, "negated_action_items": hits}, indent=2))  # fmt: skip
    print("runs with raw readings:", len(scanned), "readings:", sum(scanned.values()), "unreadable:", sum(unreadable.values()))
    print("items whose action starts with a negation:", len(hits))
    by = defaultdict(Counter)
    for h in hits:
        by[h["run"]][(h["action"].lower(), h["negated"], h["constraint"] is not None, h["routed_to_constraint_path"], h["task_action_if_unguarded"], h["change_verb"], h["pred_validation"], h["pred_transition"], h["gold_transition"], h["state_match"])] += 1
    for run, c in by.items():
        print(run)
        for k, v in c.most_common():
            fields = "action={!r} negated={} constraint={} guarded={} task={} verb={} -> {}/{} gold={} match={}"
            print("  ", v, "x", fields.format(*k))


if __name__ == "__main__":
    main()
