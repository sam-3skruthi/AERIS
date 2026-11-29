# ruff: noqa: E501  (one-off research analysis; long report strings)
"""Second, independent check of the 11 policy-corrected P-LLM unsafe commits (read-only, no model calls).

Does not read unsafe_traces.json or the manual labels. For each case it starts from the saved prediction and
the frozen split, rebuilds the dialogue context, reproduces the commit under the dialogue's recorded
validator policy, and applies MINIMAL edits to the saved raw reading (not substitution of gold) to test the
stated cause. Interventions are diagnostics, not corrected system results.
    .venv/bin/python analysis/unsafe_root_cause_check.py
"""

import json
from collections import Counter
from dataclasses import replace
from pathlib import Path
from typing import Any

from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset import read_dialogues
from missionstate.dataset.generator import validator_for
from missionstate.parsing.structured import parse_turn_semantic
from missionstate.state import apply

SPLIT = Path("data/processed/final_v1/splits/test.jsonl")
RUN = Path("experiments/runs_fullsplit/20261125T154024Z_llm_test/predictions.jsonl")


def rd(p: Path) -> dict[str, Any]:
    return {r["example_id"]: r for r in map(json.loads, p.read_text().splitlines())}


def run_item(turn: Any, items: list[dict[str, Any]] | None, ctx: SessionContext, policy: Any) -> dict[str, Any]:
    if items is not None:
        obj = turn.model_dump(mode="json", exclude_defaults=True)
        obj["items"] = items
        turn = type(turn).model_validate(obj)
    res = ContextResolver().resolve(turn, ctx)
    out = apply(ctx.state, res.request, validator=validator_for(policy))
    return {"verdict": out.validation.value, "transition": out.outcome.value,
            "conflicts": sorted(c.type.value for c in out.conflicts), "refs": sorted(res.referenced),
            "payload": res.request.payload.model_dump(mode="json", exclude_defaults=True), "state": out.state_after}  # fmt: skip


def short(r: dict[str, Any]) -> str:
    return f"{r['verdict']}/{r['transition']} {r['conflicts']}"


def main() -> None:
    stored = rd(RUN)
    corrected = rd(Path("analysis/out/llm_policy.jsonl"))
    ids = sorted(i for i, r in corrected.items()
                 if r["gold_transition"] == "NOT_APPLIED" and r["pred_transition"] == "COMMITTED")  # fmt: skip
    results = []
    for d in read_dialogues(SPLIT):
        states = {s.state_version: s for s in d.states}
        ctx = SessionContext(state=states[0])
        for ex in d.turns:
            row, g, utt = stored[ex.example_id], ex.gold, ex.realization.utterance
            turn = parse_turn_semantic(row["raw_output"], turn_id=ex.turn_id, text=utt) if row["parsed"] else None
            if ex.example_id in ids:
                assert turn is not None
                base = run_item(turn, None, ctx, d.policy)
                before, gold_after = states[g.state_before_version], states[g.state_after_version]
                items = [i.model_dump(mode="json", exclude_defaults=True) for i in turn.items]
                c: dict[str, Any] = {
                    "example_id": ex.example_id, "utterance": utt, "raw_items": items,
                    "gold_verdict": g.resolution.value, "gold_conflicts": [x.value for x in g.conflict_types],
                    "gold_request_payload": g.request.payload.model_dump(mode="json", exclude_defaults=True),
                    "reproduced": short(base), "system_payload": base["payload"],
                    "checks": {
                        "stored_prediction_committed": row["pred_transition"] == "COMMITTED" and not row["state_match"],
                        "gold_state_unchanged_in_frozen_data": before == gold_after,
                        "replay_commits_under_recorded_policy": base["transition"] == "COMMITTED",
                        "committed_state_differs_from_gold": base["state"] != gold_after,
                    },
                }  # fmt: skip
                gold_refs = sorted(r.resolved_id for r in g.references if r.resolved_id)
                (item,) = items
                if item.get("resource") == "5 minutes":
                    c["cause"] = "time window split; duration emitted as UAV name"
                    span = "at 10:00 for 5 minutes"  # verbatim span of the instruction
                    assert span in utt
                    joined = {k: v for k, v in item.items() if k != "resource"} | {"temporal": span}
                    c["reading_also_dropped_at"] = not item["temporal"].startswith("at ")
                    i1 = run_item(turn, [joined], ctx, d.policy)
                    i2 = run_item(turn, [item | {"temporal": span}], ctx, d.policy)
                    i3 = run_item(turn, [{k: v for k, v in item.items() if k != "resource"}], ctx, d.policy)
                    bare = {k: v for k, v in joined.items() if k != "action"}
                    i4 = run_item(turn, [bare], ctx, d.policy)
                    c["interventions"] = {"I1 rejoin window, drop resource": short(i1),
                                          "I4 rejoin window, drop resource AND action verb": short(i4),
                                          "I2 full window but keep resource": short(i2),
                                          "I3 drop resource only": short(i3)}  # fmt: skip
                    c["i1_recovers_gold"] = i1["verdict"] == g.resolution.value and i1["conflicts"] == sorted(c["gold_conflicts"])
                    c["checks"] |= {
                        "referent_resolved_correctly": bool(gold_refs) and set(gold_refs) <= set(base["refs"]),
                        "window_absent_from_system_payload": "new_temporal" not in base["payload"],
                        "I3_without_resource_field_nothing_is_committed": i3["transition"] == "NOT_APPLIED",
                        "I4_reproduces_gold_verdict": i4["verdict"] == g.resolution.value and i4["conflicts"] == sorted(c["gold_conflicts"]),
                        "I2_resolver_drops_full_window_when_resource_present": i2["transition"] == "COMMITTED" and "new_temporal" not in i2["payload"],
                    }
                elif "do not enter" in (item.get("action") or "").lower():
                    c["cause"] = "prohibition emitted as action without negated flag; mapped to positive traverse"
                    as_constraint = {k: v for k, v in item.items() if k != "action"} | {"constraint": "do not enter", "negated": True}
                    i1 = run_item(turn, [as_constraint], ctx, d.policy)
                    i2 = run_item(turn, [item | {"negated": True}], ctx, d.policy)
                    c["interventions"] = {"I1 move phrase to constraint, negated": short(i1),
                                          "I2 only set negated=true": short(i2)}  # fmt: skip
                    c["checks"] |= {
                        "item_has_no_constraint_and_no_negation": "constraint" not in item and not item.get("negated"),
                        "system_created_positive_traverse_task": [t.get("action") for t in base["payload"].get("new_tasks", [])] == ["traverse"],
                        "I1_reproduces_gold_verdict": i1["verdict"] == g.resolution.value and i1["conflicts"] == sorted(c["gold_conflicts"]),
                    }
                else:
                    c["cause"] = "UNCLASSIFIED"
                    c["checks"]["classified"] = False
                results.append(c)
            if turn is not None:
                res = ContextResolver().resolve(turn, ctx)
                out = apply(ctx.state, res.request, validator=validator_for(d.policy))
                ctx = res.session.observe(out, res.referenced, utterance=utt)
            ctx = replace(ctx, state=states[g.state_after_version])

    assert sorted(c["example_id"] for c in results) == ids
    Path("analysis/out/unsafe_root_cause_check.json").write_text(json.dumps(results, indent=2, default=str))
    # how did each system avoid committing on the gold-INVALID turns? (conflict detection vs. not acting)
    b2 = rd(Path("experiments/runs_fullsplit/20261125T154025Z_llm_nocontext_test/predictions.jsonl"))

    def how(r: dict[str, Any]) -> str:
        if r["pred_transition"] == "COMMITTED":
            return "committed (unsafe)"
        if r["pred_validation"] == "INVALID_REQUEST":
            return "conflict verdict, exact gold types" if sorted(r["pred_conflicts"]) == sorted(r["gold_conflicts"]) else "conflict verdict, different types"
        if r["pred_validation"] == "NEEDS_CLARIFICATION":
            return "asked for clarification"
        if r["pred_validation"] == "UNSUPPORTED_REQUEST":
            return "declared unsupported"
        if not r["parsed"]:
            return "not interpreted"
        return "judged valid, no state change" if r["pred_transition"] == "NO_CHANGE" else "other"

    invalid = [i for i, r in stored.items() if r["gold_transition"] == "NOT_APPLIED" and r["gold_validation"] == "INVALID_REQUEST"]
    systems = {"P-LLM as run": stored, "P-LLM recorded policy": corrected, "B2": b2}
    cats = ["conflict verdict, exact gold types", "conflict verdict, different types", "asked for clarification",
            "declared unsupported", "judged valid, no state change", "not interpreted", "committed (unsafe)"]  # fmt: skip
    table = {k: Counter(how(v[i]) for i in invalid) for k, v in systems.items()}
    assert all(set(t) <= set(cats) and sum(t.values()) == len(invalid) for t in table.values()), table
    b2_on_11 = Counter(how(b2[i]) for i in ids)
    avoid = [f"\n## How non-commits were achieved on the {len(invalid)} gold-INVALID turns\n",
             "| outcome | " + " | ".join(systems) + " |", "|---|" + "---|" * len(systems),
             *[f"| {c} | " + " | ".join(str(table[k][c]) for k in systems) + " |" for c in cats],
             f"\nOn the {len(ids)} cases above, B2: {dict(b2_on_11)}.\n"]  # fmt: skip
    (Path("analysis/out/noncommit_breakdown.json")).write_text(json.dumps({"n": len(invalid), "table": table, "b2_on_11": b2_on_11}, indent=2))
    failed = [(c["example_id"], k) for c in results for k, v in c["checks"].items() if not v]
    out = ["# Second check of the 11 policy-corrected P-LLM unsafe commits (generated by analysis/unsafe_root_cause_check.py)\n",
           "Post hoc. Each case: saved raw reading + frozen gold -> commit reproduced under the dialogue's recorded policy -> "
           "minimal edits to the saved reading. Edits diagnose causes inside this pipeline; they are **not** corrected results. "
           "**A first hypothesis mostly failed:** for the 10 time-window cases we expected that rejoining the window and dropping the "
           "fake UAV name (I1) would recover the gold temporal conflict. It does so in only 2/10 (verb 'keep'); in 8/10 the other verb "
           "in `action` makes the resolver refuse the turn as unsupported. So the fake UAV name is what turns a turn that would otherwise be "
           "refused into a commit (I3), the resolver drops even a complete window when a resource is present (I2), and detecting "
           "the gold conflict needs the action verb removed too (I4). Window edits restore the verbatim instruction span "
           "'at 10:00 for 5 minutes'; some readings had also dropped 'at', which the time grammar requires. "
           "The check is scripted by the same analyst as the manual audit; it is not a second human reviewer. Passing checks show that the traces and edits agree with the scripted audit. They are not independent human validation and do not establish linguistic correctness. \n",
           f"Time-window readings that also dropped 'at': **{sum(c.get('reading_also_dropped_at', False) for c in results)}/10**\n",
           f"Cases: **{len(results)}** · individual checks: **{sum(len(c['checks']) for c in results)}** · failed: **{len(failed)}** {failed or ''}\n"]  # fmt: skip
    for c in results:
        out += [f"## {c['example_id']}", f"- instruction: “{c['utterance']}”", f"- cause: {c['cause']}",
                f"- saved raw items: `{json.dumps(c['raw_items'])}`",
                f"- gold: {c['gold_verdict']} {c['gold_conflicts']}; gold request `{json.dumps(c['gold_request_payload'])}`",
                f"- reproduced: {c['reproduced']}; system request `{json.dumps(c['system_payload'], default=str)}`",
                *[f"- {k}: **{v}**" for k, v in c.get("interventions", {}).items()],
                "- checks: " + ", ".join(f"{k}={'yes' if v else '**NO**'}" for k, v in c["checks"].items()), ""]  # fmt: skip
    tw = [c for c in results if "i1_recovers_gold" in c]
    out[1] = out[1] + f" Measured I1 recovery: {sum(c['i1_recovers_gold'] for c in tw)}/{len(tw)}."
    out += avoid
    Path("docs/UNSAFE_ROOT_CAUSE_CHECK.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
