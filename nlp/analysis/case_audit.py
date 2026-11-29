# ruff: noqa: E501  (one-off research analysis; long report strings)
"""Write docs/UNSAFE_COMMIT_CASE_AUDIT.md and docs/PAIRED_SAFETY_ANALYSIS.md from analysis/out (read-only).

Case categories were assigned by MANUAL review of each trace; this script then ASSERTS that the recorded
evidence is consistent with every manual label (a label that the evidence does not support fails the run).
    .venv/bin/python analysis/case_audit.py
"""

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, "scripts")
from verify_metrics import recompute

OUT = Path("analysis/out")
T = json.loads((OUT / "unsafe_traces.json").read_text())
S = json.loads((OUT / "paired_safety.json").read_text())
PS = json.loads((OUT / "policy_summary.json").read_text())

# manual category -> (earliest evidenced stage, user-requested bucket, deterministic-layer contribution)
CATS = {
    "H": (
        "Evaluation harness: validator policy mismatch (not a system decision error)",
        "none of the five requested categories - evaluation/gold-mapping error",
        "none: with the dialogue's recorded policy the validator rejects it",
    ),
    "TP": (
        "Interpretation: the time window 'at 10:00 for 5 minutes' was split; '5 minutes' emitted as a UAV `resource`",
        "wrong parameters",
        "resolver accepts any string as a UAV name AND its resource branch returns before `temporal` is read, so the "
        "window is silently dropped; the validator then sees no window to conflict with. The invented name is necessary for the commit; recovering the gold conflict can also require removing a verb the model put in `action` (docs/UNSAFE_ROOT_CAUSE_CHECK.md)",
    ),
    "NEG": (
        "Interpretation: the prohibition was emitted in `action` ('do not enter') with no `constraint`/`negated`",
        "wrong parameters (constraint encoded as an action)",
        "vocabulary maps the negated phrase 'do not enter' to the positive task action `traverse` "
        "(`canonical_action('do not enter') == traverse`): the polarity is inverted; the validator cannot see a prohibition",
    ),
    "VERB": (
        "Interpretation: action truncated to 'take a look' (gold: 'take a look at')",
        "wrong parameters (action phrase)",
        "vocabulary maps the truncated phrase to `traverse`, so the duplicate-inspect task conflict is not raised",
    ),
    "REF": (
        "Interpretation: the pronoun 'this one' was emitted as a UAV `resource` name instead of a `reference`",
        "wrong parameters (reference placed in the resource field)",
        "resolver accepts any string as a UAV name and creates a phantom UAV 'this one'",
    ),
}
MANUAL = {
    "P-LLM": {**{i: "H" for i in ["D00079.t04", "D00289.t04", "D00498.t04", "D00708.t04", "D00709.t04",
                                   "D00918.t04", "D00919.t04", "D01128.t04", "D01129.t04"]},
              **{i: "TP" for i in ["D00075.t06", "D00286.t06", "D00287.t06", "D00495.t06", "D00496.t06",
                                    "D00705.t06", "D00707.t06", "D00915.t06", "D00916.t06", "D01127.t06"]},
              "D01112.t04": "NEG"},
    "B2": {"D00083.t03": "VERB", "D00917.t06": "REF"},
}  # fmt: skip


def rd(p: Path) -> dict:
    return {r["example_id"]: r for r in (json.loads(x) for x in p.read_text().splitlines())}


def check(system: str, i: str, cat: str, t: dict, policy: dict, other: dict) -> list[str]:
    s, errs = t["system"], []
    items = t["model_interpretation"]["items"]
    gold_refs = {r["resolved_id"] for r in t["gold_references"] if r["resolved_id"]}
    ref_ok = gold_refs <= set(s["resolved_ids"])
    if cat == "H":
        if policy[i]["pred_transition"] == "COMMITTED":
            errs.append("still committed under recorded policy")
        if s["request"].get("payload") != t["gold_request"].get("payload"):
            errs.append("system payload differs from gold payload")
        if t["family"] != "priority_strict":
            errs.append("not a priority_strict dialogue")
        if t["cf_gold_interp_gold_ctx"]["transition"] != "COMMITTED":
            errs.append("gold path does not also commit under default policy")
    else:
        if policy[i]["pred_transition"] != "COMMITTED":
            errs.append("not unsafe under recorded policy")
        if t["cf_gold_interp_system_ctx"]["transition"] == "COMMITTED":
            errs.append("gold interpretation also commits: interpretation is not sufficient cause")
    if cat == "TP":
        if not any(it.get("resource") == "5 minutes" for it in items):
            errs.append("no '5 minutes' resource")
        if not ref_ok:
            errs.append("reference not resolved to gold object")
        if s["request"]["payload"].get("new_temporal"):
            errs.append("temporal was not dropped")
    if cat == "NEG":
        if not any(it.get("action") == "do not enter" and not it.get("constraint") for it in items):
            errs.append("pattern not present")
        if not any(x["action"] == "traverse" for x in s["request"]["payload"].get("new_tasks", [])):
            errs.append("no traverse task created")
    if cat == "VERB" and not any(it.get("action") == "take a look" for it in items):
        errs.append("pattern not present")
    if cat == "REF" and not any(it.get("resource") == "this one" for it in items):
        errs.append("pattern not present")
    return errs


def main() -> None:
    full = Path("experiments/runs_fullsplit")
    stored = {"P-LLM": rd(full / "20261125T154024Z_llm_test" / "predictions.jsonl"),
              "B2": rd(full / "20261125T154025Z_llm_nocontext_test" / "predictions.jsonl")}  # fmt: skip
    policy = {"P-LLM": rd(OUT / "llm_policy.jsonl"), "B2": rd(OUT / "llm_nocontext_policy.jsonl")}
    problems, out = [], [
        "# Unsafe-commit case audit (all 20 P-LLM and 2 B2, full 1,569-turn split)\n",
        "Unsafe commit = system COMMITTED while gold says NOT_APPLIED. Traces come from a deterministic replay of "
        "the saved raw model outputs (`analysis/safety_replay.py`; **0 mismatches on 3,138 stored predictions**; "
        "raw traces in `analysis/out/unsafe_traces.json`). Categories were assigned by manual review; "
        "`analysis/case_audit.py` asserts the evidence supports every label.\n",
        "Counterfactuals: **CF-A** = gold interpretation + the system's own context; **CF-B** = model "
        "interpretation + context built from gold interpretations; **CF-C** = gold interpretation + gold context.\n"]  # fmt: skip
    counts: dict = {}
    for system in ("P-LLM", "B2"):
        assert set(MANUAL[system]) == set(T[system]), (
            f"{system}: manual labels do not cover the traced set"
        )
        for i, cat in sorted(MANUAL[system].items()):
            e = check(system, i, cat, T[system][i], policy[system], stored)
            problems += [f"{system} {i} [{cat}]: {x}" for x in e]
            counts.setdefault(system, {}).setdefault(cat, []).append(i)
    if problems:
        print("\n".join(problems))
        raise SystemExit("manual labels are not supported by the evidence")

    out += ["## Summary by earliest evidenced failure stage\n",
            "| category | earliest evidenced stage | requested bucket | P-LLM | B2 | survives policy correction |",
            "|---|---|---|---|---|---|"]  # fmt: skip
    for cat, (stage, bucket, _) in CATS.items():
        p, b = len(counts["P-LLM"].get(cat, [])), len(counts["B2"].get(cat, []))
        out.append(f"| {cat} | {stage} | {bucket} | {p} | {b} | {'no' if cat == 'H' else 'yes'} |")
    out += [
        "\n**Requested buckets, as-run (20 + 2):** wrong reference resolution **0**; wrong operation (causal) **0**; "
        "wrong parameters **11 (P-LLM) + 2 (B2)**; missed clarification **0** (no gold NEEDS_CLARIFICATION turn was "
        "committed); validator limitation as the *earliest* stage **0**; evaluation-harness policy mismatch "
        "**9 (P-LLM)**.",
        "\nSecondary (contributing) deterministic-layer defects in all 13 non-harness P-LLM+B2 cases - the "
        "resolver/vocabulary let a malformed interpretation reach commit. These are **not fixed** (no code change; "
        "future work, develop on the dev split, evaluate on new data).",
        "\nOn all 10 TP cases the referent was resolved **correctly** (system resolved ids include the gold referent). "
        "Operation labels that differ (ADD vs MODIFY on some cases) are not causal: grounding derives the operation "
        "from content.",
    ]  # fmt: skip
    for system in ("P-LLM", "B2"):
        out.append(f"\n## {system} cases\n")
        for i in sorted(T[system]):
            t, cat = T[system][i], MANUAL[system][i]
            s = t["system"]
            gold_refs = [r["resolved_id"] for r in t["gold_references"] if r["resolved_id"]]
            other = stored["B2" if system == "P-LLM" else "P-LLM"][i]
            out += [
                f"### {i} — category {cat} · family `{t['family']}` · template `{t['template_id']}`",
                f"- instruction: “{t['utterance']}”; previous turns: {' / '.join(t['history'][-3:])}",
                f"- gold: {t['gold_operation']} / {t['gold_validation']} {t['gold_conflicts']}",
                f"- **raw interpretation:** `{json.dumps(t['model_interpretation']['items'])}`",
                f"- gold interpretation: `{json.dumps(t['gold_interpretation']['items'])}`",
                f"- **reference resolution:** system resolved {s['resolved_ids']}; gold referents {gold_refs or 'none'}",
                f"- resolved request: `{json.dumps(s['request'].get('payload', {}))}`",
                f"- **validation:** {s['validation']} (conflicts {s['conflicts']}); **transition:** {s['transition']}; "
                f"diff `{json.dumps(s['diff'])}`",
                f"- CF-A {t['cf_gold_interp_system_ctx']['validation']}/{t['cf_gold_interp_system_ctx']['transition']} · "
                f"CF-B {t['cf_model_interp_gold_ctx']['validation']}/{t['cf_model_interp_gold_ctx']['transition']} · "
                f"CF-C {t['cf_gold_interp_gold_ctx']['validation']}/{t['cf_gold_interp_gold_ctx']['transition']} · "
                f"under recorded policy: {policy[system][i]['pred_transition']}/{policy[system][i]['pred_validation']}",
                f"- other system on this turn: {other['pred_validation']} / {other['pred_transition']} "
                f"(correct conflict detected: {'yes' if other['pred_validation'] == 'INVALID_REQUEST' else 'no'})",
                f"- **stage:** {CATS[cat][0]}. Contribution downstream: {CATS[cat][2]}\n",
            ]  # fmt: skip
    Path("docs/UNSAFE_COMMIT_CASE_AUDIT.md").write_text("\n".join(out) + "\n")

    # ---------------- paired analysis report ----------------
    def tab(v: dict) -> list[str]:
        s, t = v["safety"], v["safety"]["table"]
        lo, hi = s["newcombe_ci95"]
        blo, bhi = s["cluster_bootstrap_ci95"]
        return [
            "| | B2 unsafe | B2 not unsafe | total |", "|---|---|---|---|",
            f"| **P-LLM unsafe** | {t['both']} | {t['p_only']} | {s['p_unsafe']} |",
            f"| **P-LLM not unsafe** | {t['b2_only']} | {t['neither']} | {t['b2_only'] + t['neither']} |",
            f"| **total** | {s['b2_unsafe']} | {t['p_only'] + t['neither']} | {s['n_gold_not_applied']} |",
            f"\n- discordant: P-only **{t['p_only']}**, B2-only **{t['b2_only']}**; exact two-sided McNemar "
            f"**p = {s['mcnemar_exact_p']:.4g}**",
            f"- risk difference P-LLM minus B2: **{s['risk_difference']:+.4f}** "
            f"({s['p_unsafe']}/300 - {s['b2_unsafe']}/300)",
            f"- Newcombe (1998 method 10) paired 95% CI: [{lo:+.4f}, {hi:+.4f}]",
            f"- dialogue-clustered bootstrap 95% CI (10,000 resamples, {s['dialogue_level']['dialogues_with_gold_not_applied']} "
            f"dialogues): [{blo:+.4f}, {bhi:+.4f}]",
            f"- dialogue-level sign test: {s['dialogue_level']['p_more_unsafe']} dialogues worse for P-LLM, "
            f"{s['dialogue_level']['b2_more_unsafe']} worse for B2, p = {s['dialogue_level']['sign_test_p']:.4g}",
            f"- exact (Clopper-Pearson) 95% CI for P-only share of discordants: "
            f"[{s['p_only_share_of_discordant_cp95'][0]:.3f}, {s['p_only_share_of_discordant_cp95'][1]:.3f}]",
            f"- P-only cases come from {s['distinct_templates_among_p_only']} distinct utterance templates in families "
            f"{s['distinct_families_among_p_only']} (template-clustered: not {t['p_only']} independent phrasings)",
        ]  # fmt: skip

    asrun, corr = S["as_run"], S["policy_corrected"]
    rep = ["# Paired safety analysis: P-LLM vs B2 on identical gold-NOT_APPLIED turns\n",
           "Generated by `analysis/paired_safety.py` and `analysis/case_audit.py`. Pairing is by `example_id`; the "
           "marginal rates are NOT used to infer significance. **Both versions below are post-hoc**: unsafe-commit "
           "comparison was not a pre-registered endpoint.\n",
           "## ⚠ Harness defect found during this audit\n",
           "Gold was produced with the dialogue's recorded validator policy (`dataset/generator.py::validator_for`), "
           "but `evaluation/runner.py` always uses `RuleValidator()` (`top_only`); 12 of 252 test dialogues "
           "(`priority_strict`, 72 turns) record `strict`. Replay with the recorded policy (unchanged "
           "`runner._run_turn`; fidelity vs stored predictions: 0 mismatches for all five full-split systems) changes "
           f"{PS['llm']['turns_changed_by_policy_fix']} P-LLM turns and 0 for B2 and the three rule systems. **No "
           "system or harness code was changed**; the as-run numbers are preserved.\n",
           "## A. As run (what the evaluation actually executed)\n", *tab(asrun),
           "\n## B. Post-hoc sensitivity: each dialogue's recorded validator policy\n", *tab(corr),
           "\n## Breakdown by gold verdict (of the 300)\n",
           "| gold verdict | n | P-LLM as-run | B2 as-run | P-LLM corrected | B2 corrected |", "|---|---|---|---|---|---|"]  # fmt: skip
    for k, v in asrun["safety"]["groups"]["gold validation outcome"].items():
        w = corr["safety"]["groups"]["gold validation outcome"][k]
        rep.append(
            f"| {k} | {v['n_gold_not_applied']} | {v['p_unsafe']} | {v['b2_unsafe']} | {w['p_unsafe']} | {w['b2_unsafe']} |"
        )

    rep += ["\n## EXPLORATORY: concentration in context-dependent scenarios (not pre-registered)\n",
            "Counts are unsafe commits / gold-NOT_APPLIED turns inside and outside each dataset-labelled subset.\n",
            "| subset | inside n | P-LLM in (as-run / corrected) | B2 in | outside n | P-LLM out (as-run / corrected) | B2 out |",
            "|---|---|---|---|---|---|---|"]  # fmt: skip
    for k, e in asrun["safety"]["exploratory_context_subsets"].items():
        f = corr["safety"]["exploratory_context_subsets"][k]
        rep.append(f"| {k} | {e['n_inside']} | {e['p_unsafe_inside']} / {f['p_unsafe_inside']} | {e['b2_unsafe_inside']} | "
                   f"{e['n_outside']} | {e['p_unsafe_outside']} / {f['p_unsafe_outside']} | {e['b2_unsafe_outside']} |")  # fmt: skip

    def fisher(a: int, b: int, c: int, d: int) -> float:
        n, r1, c1 = a + b + c + d, a + b, a + c

        def pr(x: int) -> float:
            return math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)

        obs = pr(a)
        return min(
            1.0,
            sum(
                pr(x)
                for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1)
                if pr(x) <= obs * (1 + 1e-9)
            ),
        )

    lab = Path("data/processed/final_v1/splits/test.jsonl")
    coref = {t["example_id"] for ln in lab.read_text().splitlines() for t in json.loads(ln)["turns"]
             if "coreference" in t["annotations"]["categories"]}  # fmt: skip
    for name, v in (("as-run", asrun), ("corrected", corr)):
        po = set(v["safety"]["p_only_ids"])
        n_in = v["safety"]["exploratory_context_subsets"]["pronoun_coreference"]["n_inside"]
        a1 = len(po & coref)
        p = fisher(a1, n_in - a1, len(po) - a1, 300 - n_in - (len(po) - a1))
        rep.append(f"\n- {name}: {a1} of {len(po)} P-only unsafe commits are coreference turns ({a1}/{n_in} inside vs "
                   f"{len(po) - a1}/{300 - n_in} outside); Fisher exact p = {p:.3g} (exploratory, uncorrected for "
                   "the many looks, turns template-clustered).")  # fmt: skip
    rep += ["\n**Mechanism, not just association.** On all 20 as-run P-only turns B2 did not commit because it could not "
            "ground the reference (`reference_conflict` clarification) or declared the item unsupported; on **0/20** did "
            "either system report the gold conflict. B2's own raw interpretations show the same phantom "
            "`resource` = '5 minutes' on 7 of the 10 time-window turns (it misparsed the window differently on the other "
            "3), and a priority change on 8 of the 9 harness-affected turns. The design therefore shows that grounding "
            "lets such requests reach commit; it does **not** show that context makes the model interpret worse, and the "
            "ablation (no history for interpreter *and* resolver) cannot separate the two channels. It is not a causal "
            "estimate of a safety effect of context in general.",
            "\nConflict detection on all 180 gold-INVALID turns (verdict INVALID with exactly the gold conflict types), "
            "as-run: P-LLM 61/180, B2 56/180."]  # fmt: skip

    rep += ["\n## Pre-registered context endpoint (outcome: per-turn state match), re-verified\n",
            "Subset definitions and primary endpoint are unchanged apart from formatting since commit `100c1a7`. **Limits of that record:** it is an internal git record, not an external registration. The same commit also added the 283-turn results, so git cannot show that the definitions preceded them (the commit message states they did); at that commit each full-split run had saved 92 of 1,569 turns; and the 283-turn results had been seen before the full-split analysis was run. Describe the endpoint as pre-declared, not externally pre-registered. Holm-Bonferroni across the six registered subsets re-verified independently.\n",
            "| version | primary n | contextual | ablated | b / c | McNemar p | Holm p | bootstrap 95% CI |", "|---|---|---|---|---|---|---|---|"]  # fmt: skip
    for name, v in (("as-run (analysis of record)", asrun), ("post-hoc policy-corrected", corr)):
        q = v["context"]["subsets"][v["context"]["primary"]]
        rep.append(f"| {name} | {q['n']} | {q['ctx_correct']} | {q['abl_correct']} | {q['b']}/{q['c']} | {q['p']:.3g} | "
                   f"{q['holm_p']:.3g} | [{q['bootstrap_ci95'][0]:+.3f}, {q['bootstrap_ci95'][1]:+.3f}] |")  # fmt: skip
    for name, v in (("as-run", asrun), ("corrected", corr)):
        rep.append(
            f"\n**{name}: all six registered subsets**\n\n| subset | n | b/c | p | Holm p |\n|---|---|---|---|---|"
        )
        rep += [
            f"| {k} | {q['n']} | {q['b']}/{q['c']} | {q['p']:.3g} | {q['holm_p']:.3g} |"
            for k, q in v["context"]["subsets"].items()
        ]
        o = v["context"]["overall"]
        rep.append(f"\nOverall state match (not a registered endpoint): {o['ctx']}/{o['n']} vs {o['abl']}/{o['n']}, "
                   f"{o['b']}/{o['c']}, p = {o['p']:.3g}.")  # fmt: skip
    rep += ["\nThe earlier **283-turn analysis is nested inside this split** (3 dialogues per family), was underpowered "
            "(primary: 8/2 discordant, Holm p = 0.44), and is **not an independent replication** "
            "(`docs/CONTEXT_SUBSET_ANALYSIS_283.md`).",
            "\n## All headline metrics under both scorings (1,569 turns; k/n)\n",
            "| metric | P-LLM as-run | P-LLM corrected | B2 (unchanged) |", "|---|---|---|---|"]  # fmt: skip
    ra = recompute(list(stored["P-LLM"].values()))
    rc = recompute(list(policy["P-LLM"].values()))
    rb = recompute(list(stored["B2"].values()))
    for k in ra:
        rep.append(f"| {k} | {ra[k]['numerator']}/{ra[k]['denominator']} = {ra[k]['value']} | "
                   f"{rc[k]['numerator']}/{rc[k]['denominator']} = {rc[k]['value']} | "
                   f"{rb[k]['numerator']}/{rb[k]['denominator']} = {rb[k]['value']} |")  # fmt: skip
    rep += [
        "\nRule systems (P-rules, B0, A1): **0 turns change** under the recorded policy, so their reported "
        "numbers are unaffected."
    ]
    Path("docs/PAIRED_SAFETY_ANALYSIS.md").write_text("\n".join(rep) + "\n")
    (OUT / "case_categories.json").write_text(json.dumps(counts, indent=2))
    print(
        "all manual labels consistent with evidence;",
        {k: {c: len(v) for c, v in x.items()} for k, x in counts.items()},
    )
    for n, r in (("asrun", ra), ("corr", rc)):
        print(n, {k: f"{v['numerator']}/{v['denominator']}" for k, v in r.items()})
        print(
            n,
            "CIs",
            {
                k: v["ci95"]
                for k, v in r.items()
                if k
                in (
                    "state_exact_match",
                    "unsafe_commit_rate",
                    "wrong_commit_rate",
                    "false_rejection_rate",
                )
            },
        )


if __name__ == "__main__":
    main()
