"""Dataset generator, realization, splitting and validation (Task 5)."""

from collections import Counter
from pathlib import Path

import pytest

from missionstate.dataset import (
    FAMILIES,
    Category,
    DialogueRecord,
    Split,
    generate,
    generate_dialogue,
    manifest,
    read_dialogues,
    report_markdown,
    split_for,
    validate,
    write_dialogues,
)
from missionstate.dataset import realization as rz
from missionstate.dataset.generator import split_for as _sf  # noqa: F401
from missionstate.schema import TransitionOutcome, ValidationOutcome

SEED = 4242


@pytest.fixture(scope="module")
def records() -> list[DialogueRecord]:
    return generate(SEED, 4 * len(FAMILIES))  # four rounds: 2 train / 1 dev / 1 test per family


# --- determinism & reproducibility --------------------------------------------------------


def test_generation_is_deterministic(records: list[DialogueRecord]) -> None:
    again = generate(SEED, 4 * len(FAMILIES))
    assert [r.model_dump_json() for r in again] == [r.model_dump_json() for r in records]
    # a single dialogue is reproducible from its seed plus the replayed allocation
    from missionstate.dataset.allocation import FirstTurnAllocator
    from missionstate.dataset.generator import build_dialogue

    grants = {r.dialogue_id: g for r, g in FirstTurnAllocator(SEED, FAMILIES).replay(records)}
    r3 = records[3]
    assert build_dialogue(r3.generation_seed, 3, oracle=grants[r3.dialogue_id].oracle()) == r3
    assert generate_dialogue(SEED, 3) != r3  # without the allocation the first turn differs


def test_seeds_are_unique_and_recorded(records: list[DialogueRecord]) -> None:
    seeds = [r.generation_seed for r in records]
    assert len(set(seeds)) == len(seeds)
    for r in records:
        assert all(t.generation_seed == r.generation_seed for t in r.turns)
        assert all(t.realization.template_id in rz.BY_ID for t in r.turns)


def test_different_master_seed_changes_content() -> None:
    a, b = generate_dialogue(1, 0), generate_dialogue(2, 0)
    assert a.generation_seed != b.generation_seed
    assert [t.realization.utterance for t in a.turns] != [t.realization.utterance for t in b.turns]


# --- gold independence from language ---------------------------------------------------------


def test_gold_is_step_defined_and_executes_to_the_stored_state(
    records: list[DialogueRecord],
) -> None:
    """DEC-037: gold requests come from the step spec; executing them with the engine
    reproduces every stored state/diff/verdict (hard check). The resolver is not in the chain."""
    rep = validate(records)
    assert rep.ok, rep.issues[:5]
    assert all(t.gold.gold_source == "step" and t.gold.step for r in records for t in r.turns)
    assert rep.resolver_total == rep.text_replay_total == rep.turns


def test_generator_never_imports_context() -> None:
    import ast

    src = Path(__file__).resolve().parents[2] / "src" / "missionstate" / "dataset"
    for name in ("generator.py", "steps.py", "gold.py", "world.py", "realization.py"):
        tree = ast.parse((src / name).read_text(encoding="utf-8"))
        mods = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        assert not any(m.startswith("missionstate.context") for m in mods), name


def test_resolver_agreement_is_a_measurement_and_is_reported(records: list[DialogueRecord]) -> None:
    rep = validate(records)
    assert 0 <= rep.resolver_request_agree <= rep.resolver_total
    assert rep.resolver_request_agree == rep.resolver_total, rep.resolver_disagreements[:5]
    assert rep.resolver_state_agree == rep.resolver_total


def test_split_math() -> None:
    from missionstate.dataset.scaling import split_math, weighted_schedule

    n = len(FAMILIES)  # 15
    assert split_math(4) == {"train": 2 * n, "test": n, "dev": n}  # pilot: 2/1/1 per family
    assert split_math(10) == {"train": 6 * n, "test": 2 * n, "dev": 2 * n}  # 6/2/2 per family
    sched = weighted_schedule()
    s = len(sched)
    assert split_math(30, sched) == {"train": 18 * s, "test": 6 * s, "dev": 6 * s}
    # every dialogue index maps to exactly one split, by round only
    for i in range(3 * s):
        assert split_for(i, sched) == split_for(i + 10 * s, sched)


def test_scaling_plan_meets_minimums(records: list[DialogueRecord]) -> None:
    from missionstate.dataset.scaling import SCALING_ROUNDS, measured_yields, minimal_rounds, plan

    y = measured_yields(records)
    p = plan(SCALING_ROUNDS, y)
    assert p.ok, p.shortfalls
    assert 0 < minimal_rounds(y) <= SCALING_ROUNDS
    assert p.split_counts["train"] == 3 * p.split_counts["test"] == 3 * p.split_counts["dev"]


def test_all_ten_actions_are_covered(records: list[DialogueRecord]) -> None:
    """DEC-044: every contract action has a direct example, a contextual (later-turn)
    example, and a held-out realization somewhere in a 4-round generation."""
    from missionstate.schema.ontology import TaskAction

    direct: set[str] = set()
    contextual: set[str] = set()
    held: set[str] = set()
    for r in records:
        for t in r.turns:
            g = t.gold
            for nt in g.request.payload.new_tasks:
                direct.add(nt.action.value)
                if (
                    t.realization.template_pool == "held_out"
                    or t.realization.lexicon_pool == "held_out"
                ):
                    held.add(nt.action.value)
            after = r.state(g.state_after_version)
            for ch in g.request.payload.task_changes:
                task = next((x for x in after.tasks if x.task_id == ch.task_id), None)
                if task:
                    contextual.add(task.action.value)
            for rid in g.request.payload.remove_ids:
                task = next((x for x in after.tasks if x.task_id == rid), None)
                if task:
                    contextual.add(task.action.value)
    every = {a.value for a in TaskAction}
    assert direct == every, every - direct
    assert contextual == every, every - contextual
    assert held == every, every - held


def test_hard_set_labels_and_unique_turn_statistics(records: list[DialogueRecord]) -> None:
    rep = validate(records)
    assert rep.ok
    assert rep.hard_set_unique_turns <= rep.hard_set_test_turns
    assert sum(rep.hard_set_counts.values()) >= rep.hard_set_unique_turns
    for r in records:
        for t in r.turns:
            if r.split is not Split.TEST:
                assert t.annotations.hard_sets == ()


def test_manifest_and_reproducibility_checks(records: list[DialogueRecord]) -> None:
    from missionstate.dataset import manifest

    m = manifest(records, SEED)
    rep = validate(records, m)
    assert rep.ok and rep.reproducibility_checked == len(records)
    tampered = m.model_copy(update={"template_registry_hash": "0" * 16})
    assert "manifest_hash" in {i.check for i in validate(records, tampered).issues}


def test_policy_is_recorded_and_used(records: list[DialogueRecord]) -> None:
    strict = [r for r in records if r.scenario_family == "priority_strict"]
    assert strict and all(r.policy.priority_policy == "strict" for r in strict)
    assert any(
        "priority_conflict" in [c.value for c in t.gold.conflict_types]
        for r in strict
        for t in r.turns
    )


def test_compound_operations_annotation(records: list[DialogueRecord]) -> None:
    """DEC-042: primary operation + atomic operation set."""
    seen = set()
    for r in records:
        for t in r.turns:
            seen.add((t.gold.operation.value, t.gold.operations))
            assert t.gold.operation.value in [
                o.value for o in t.gold.operations
            ] or t.gold.operations == ("NO_OP",)
    assert ("ADD", ("ADD", "MODIFY")) in seen  # "Add X and put it first"


def test_near_duplicate_policy_shapes() -> None:
    from missionstate.dataset.validate import NearDuplicatePolicy as P

    assert P.shape("Survey Zone A.") == P.shape("Survey Zone K.") == "survey ENT"
    assert P.shape("Inspect North Tower.") == P.shape("Inspect Harbour Mast.")
    assert P.shape("Use UAV-1 for it.") == P.shape("Use UAV-12 for it.")


def test_audit_chain_renders(records: list[DialogueRecord]) -> None:
    from missionstate.dataset import audit_markdown

    text = audit_markdown(records, sample=2, seed=1)
    assert "**step**" in text and "**gold request**" in text and "**equality**" in text


def test_states_referenced_not_duplicated(records: list[DialogueRecord]) -> None:
    for r in records:
        assert [s.state_version for s in r.states] == list(range(len(r.states)))
        for t in r.turns:
            assert t.gold.state_after_version < len(r.states)
            if t.gold.transition is TransitionOutcome.COMMITTED:
                assert t.gold.state_after_version == t.gold.state_before_version + 1
            else:
                assert t.gold.state_after_version == t.gold.state_before_version


# --- categories & outcomes ---------------------------------------------------------------------


def test_every_family_and_category_is_covered(records: list[DialogueRecord]) -> None:
    assert {r.scenario_family for r in records} == set(FAMILIES)
    cats = Counter(c for r in records for t in r.turns for c in t.annotations.categories)
    core = set(Category) - {Category.OOD_LEXICAL, Category.OOD_PATTERN}
    assert core <= set(cats), core - set(cats)


def test_outcome_categories_are_consistent(records: list[DialogueRecord]) -> None:
    for r in records:
        for t in r.turns:
            c = set(t.annotations.categories)
            if Category.AMBIGUITY in c:
                assert t.gold.resolution is ValidationOutcome.NEEDS_CLARIFICATION
            if Category.UNSUPPORTED in c:
                assert t.gold.resolution is ValidationOutcome.UNSUPPORTED_REQUEST
            if Category.NO_OP in c:
                assert t.gold.transition is TransitionOutcome.NO_CHANGE
            if t.gold.resolution is ValidationOutcome.INVALID_REQUEST:
                assert t.gold.conflict_types


# --- realization ---------------------------------------------------------------------------------


def test_templates_never_drop_semantics(records: list[DialogueRecord]) -> None:
    for r in records:
        for t in r.turns:
            u = t.realization.utterance
            assert " ." not in u and "  " not in u and "{" not in u
            low = u.lower()  # a slot may open the sentence ("Second priority: survey ...")
            for item in t.gold.turn_semantic.items:
                if item.temporal:
                    assert item.temporal.lower() in low
                if item.priority:
                    assert item.priority in low or _short(item.priority) in low


def _short(p: str) -> str:
    return {"the top priority": "first", "the highest priority": "first"}.get(p, p)


def test_template_registry_is_hashed_and_pools_respected(records: list[DialogueRecord]) -> None:
    assert len(rz.registry_hash()) == 16
    for r in records:
        for t in r.turns:
            if r.split is not Split.TEST:
                assert (
                    t.realization.template_pool == "core" and t.realization.lexicon_pool == "core"
                )


# --- splitting & leakage -----------------------------------------------------------------------


def test_split_is_dialogue_level_and_family_stratified() -> None:
    per_family = {f: Counter() for f in FAMILIES}  # type: ignore[var-annotated]
    for i in range(10 * len(FAMILIES)):
        per_family[FAMILIES[i % len(FAMILIES)]][split_for(i)] += 1
    for counts in per_family.values():
        assert counts == Counter({Split.TRAIN: 6, Split.DEV: 2, Split.TEST: 2})


def test_no_entity_name_overlap_between_train_and_eval(records: list[DialogueRecord]) -> None:
    names = {s: set() for s in Split}  # type: ignore[var-annotated]
    for r in records:
        names[r.split] |= {e.name for e in r.states[-1].spatial_entities}
    assert not names[Split.TRAIN] & (names[Split.DEV] | names[Split.TEST])


# --- validator catches corruption ---------------------------------------------------------------


def test_validator_detects_corrupted_gold(records: list[DialogueRecord]) -> None:
    rec = records[0]
    turn = rec.turns[0]
    bad_turn = turn.model_copy(
        update={"gold": turn.gold.model_copy(update={"state_after_version": 0})}
    )
    corrupted = rec.model_copy(update={"turns": (bad_turn, *rec.turns[1:])})
    rep = validate([corrupted])
    assert not rep.ok and {i.check for i in rep.issues} & {
        "gold_execution_state",
        "reference_integrity",
    }


def test_validator_detects_seed_and_template_leakage(records: list[DialogueRecord]) -> None:
    a, b = records[0], records[1]
    dup_seed = b.model_copy(
        update={"scenario": b.scenario.model_copy(update={"generation_seed": a.generation_seed})}
    )
    rep = validate([a, dup_seed])
    assert "seed_leakage" in {i.check for i in rep.issues}
    train_rec = next(r for r in records if r.split is Split.TRAIN)
    t0 = train_rec.turns[0]
    leaked = t0.model_copy(
        update={"realization": t0.realization.model_copy(update={"template_pool": "held_out"})}
    )
    rep2 = validate([train_rec.model_copy(update={"turns": (leaked, *train_rec.turns[1:])})])
    assert "template_leakage" in {i.check for i in rep2.issues}


# --- io ---------------------------------------------------------------------


def test_jsonl_round_trip(tmp_path: Path, records: list[DialogueRecord]) -> None:
    path = tmp_path / "d.jsonl"
    write_dialogues(records, path)
    assert read_dialogues(path) == records
    m = manifest(records, SEED)
    assert m.turns == sum(len(r.turns) for r in records) and m.master_seed == SEED


def test_every_step_type_has_three_held_out_templates() -> None:
    """Protocol §6: >=3 held-out (test-only) templates per realized step type."""
    from collections import Counter

    from missionstate.dataset import realization as rz

    held = Counter(t.step_type for t in rz.TEMPLATES if t.pool == "held_out")
    step_types = {t.step_type for t in rz.TEMPLATES}
    short = {s: held.get(s, 0) for s in step_types if held.get(s, 0) < 3}
    assert not short, short


def test_human_audit_sampler_is_deterministic_and_stratified(
    records: list[DialogueRecord],
) -> None:
    from missionstate.dataset.human_audit import (
        CHECKLIST,
        cells_below_minimum,
        review_sheet_markdown,
        sample_for_audit,
    )

    a = sample_for_audit(records, seed=3, per_cell=2)
    b = sample_for_audit(records, seed=3, per_cell=2)
    assert [e.example_id for e in a.items] == [e.example_id for e in b.items]
    assert [e.example_id for e in a.repeats] == [e.example_id for e in b.repeats]
    assert set(a.cells) == {(f, s.value) for f in FAMILIES for s in Split}
    assert all(n == 2 for n in a.cells.values()) and not cells_below_minimum(a)
    assert len(a.repeats) == -(-a.size // 10)  # ceil(10 %)
    assert {e.example_id for e in a.repeats} <= {e.example_id for e in a.items}
    sheet = review_sheet_markdown(a)
    assert all(q in sheet for q, _ in CHECKLIST) and "Self-consistency" in sheet
    # pilot-scale cells are reported as below the 20-turn minimum, not silently padded
    full = sample_for_audit(records, seed=3)
    assert cells_below_minimum(full)


def test_audit_math_is_families_times_splits_not_schedule_length(
    records: list[DialogueRecord],
) -> None:
    """Owner check 1: 'family' in the audit = scenario family (|FAMILIES|), not S."""
    from missionstate.dataset.scaling import (
        AUDIT_TURNS_PER_CELL,
        SCALING_ROUNDS,
        audit_cell_shortfalls,
        audit_sample_size,
        measured_yields,
        plan,
        weighted_schedule,
    )

    n = len(FAMILIES)
    assert audit_sample_size() == n * 3 * AUDIT_TURNS_PER_CELL
    assert len(weighted_schedule()) > n  # S != family count
    assert audit_sample_size(weighted_schedule()) == audit_sample_size()  # slots collapse
    p = plan(SCALING_ROUNDS, measured_yields(records))
    assert set(p.estimated_cell_turns) == set(FAMILIES)
    assert audit_cell_shortfalls(p) == {}  # every final cell can supply 20 turns


def test_all_eight_conflict_types_are_generated(records: list[DialogueRecord]) -> None:
    """Owner check 2: every ConflictType has a gold example; task_conflict has a direct
    (ADD) and a contextual (MODIFY by reference) instance and a held-out realization."""
    from missionstate.schema import ConflictType, UpdateOperation

    seen: set[str] = set()
    task_ops: set[str] = set()
    task_held = False
    for r in records:
        for t in r.turns:
            for c in t.gold.conflict_types:
                seen.add(c.value)
                if c is ConflictType.TASK_CONFLICT:
                    task_ops.add(t.gold.operation.value)
                    if t.realization.template_pool == "held_out":
                        task_held = True
    assert seen == {c.value for c in ConflictType}, {c.value for c in ConflictType} - seen
    assert task_ops >= {UpdateOperation.ADD.value, UpdateOperation.MODIFY.value}
    # held-out realization: a TEST dialogue of the family drawn with held-out patterns
    # (the 4-round fixture has one test dialogue per family; try a few seeds)
    from missionstate.dataset.generator import build_dialogue

    idx = len(FAMILIES) + FAMILIES.index("task_duplication")  # round 1 = TEST
    for seed in range(20):
        rec = build_dialogue(seed, idx)
        assert rec.split is Split.TEST
        if any(
            ConflictType.TASK_CONFLICT in t.gold.conflict_types
            and t.realization.template_pool == "held_out"
            for t in rec.turns
        ):
            task_held = True
            break
    assert task_held


def test_hard_set_matrix_is_symmetric_with_membership_diagonal(
    records: list[DialogueRecord],
) -> None:
    rep = validate(records)
    m = rep.hard_set_matrix
    for a, row in m.items():
        assert row[a] == rep.hard_set_counts[a]
        for b, v in row.items():
            assert m[b][a] == v
    assert sum(rep.hard_set_counts.values()) >= rep.hard_set_unique_turns
    assert "Co-membership matrix" in report_markdown(rep)


def test_capacity_specs_match_builders() -> None:
    """DEC-050: the declared first-step factors must bound what the builders produce
    (empirical distinct first turns <= analytic capacity) for every family and split."""
    from missionstate.dataset.capacity import FIRST_STEPS, analytic_capacity, empirical_capacity

    assert set(FIRST_STEPS) == set(FAMILIES)
    for fam in FAMILIES:
        for split in Split:
            an = analytic_capacity(fam, split)
            emp = empirical_capacity(fam, split, samples=80)
            assert 0 < emp.distinct <= an, (fam, split, emp, an)


def test_capacity_guard_on_frozen_schedules() -> None:
    """Pilot (4 uniform rounds) must be safe; the final schedule's verdict is whatever
    the shared-space math says (reported, never asserted green here)."""
    from missionstate.dataset.capacity import capacity_report, supply
    from missionstate.dataset.scaling import SCALING_ROUNDS, weighted_schedule

    pilot = capacity_report(4, FAMILIES)
    assert pilot.ok and not pilot.warned
    final = capacity_report(SCALING_ROUNDS, weighted_schedule())
    assert sum(supply(SCALING_ROUNDS, weighted_schedule()).values()) == 1260
    assert final.ok == (not final.failed)
    for c in final.cells:
        assert c.group_supply >= c.supply and c.family in c.group
        assert c.saturation == c.group_supply / c.analytic


def test_generate_is_strict_about_exhausted_reseeds() -> None:
    """A schedule whose supply exceeds first-turn capacity must raise (pool exhausted),
    never emit duplicates silently; below capacity no first-turn re-seed ever happens."""
    from missionstate.dataset.generator import CapacityError, GenerationStats

    st = GenerationStats()
    with pytest.raises(CapacityError, match=r"pool .* exhausted"):
        generate(SEED, 300, schedule=("declaration_and_alias",), stats=st)  # train 180 > 96
    assert st.first_turn_retries == 0  # allocation never re-seeds for turn 1
    # below capacity: every first turn distinct, no re-seeds at all
    st2 = GenerationStats()
    recs = generate(SEED, 60, schedule=("declaration_and_alias",), stats=st2)
    firsts = [r.turns[0].realization.utterance for r in recs]
    assert len(set(firsts)) == 60 and st2.retries == 0
    assert "duplicate" not in {i.check for i in validate(recs).issues}


def test_entity_pools_are_pairwise_disjoint_across_three_splits() -> None:
    from missionstate.dataset.world import POOLS, all_names

    seen: dict[str, Split] = {}
    for split in Split:
        for name in all_names(split):
            assert name not in seen, (name, seen.get(name), split)
            seen[name] = split
    for p in POOLS.values():
        assert len(p.zones) >= 24 and len(p.routes) >= 10 and len(p.structures) >= 16
        assert len(p.waypoints) >= 8
        assert set(p.aliases) <= set(p.zones) | set(p.routes) | set(p.structures)


def test_allocation_is_without_replacement_and_deterministic() -> None:
    """DEC-051: candidates are issued from a seeded permutation, never twice, and the
    same (seed, schedule, dialogue sequence) yields the same grants."""
    from missionstate.dataset.allocation import FirstTurnAllocator, digits_of
    from missionstate.dataset.generator import dialogue_seed

    a, b = FirstTurnAllocator(SEED, FAMILIES), FirstTurnAllocator(SEED, FAMILIES)
    ga = [a.allocate(i, dialogue_seed(SEED, i, 0), set()) for i in range(2 * len(FAMILIES))]
    gb = [b.allocate(i, dialogue_seed(SEED, i, 0), set()) for i in range(2 * len(FAMILIES))]
    assert [g.trace for g in ga] == [g.trace for g in gb]
    assert len({g.key for g in ga}) == len(ga)  # all first turns distinct
    for g in ga:
        assert digits_of(g.ordinal, g.radix) == g.digits
    other = FirstTurnAllocator(SEED + 1, FAMILIES)
    go = [other.allocate(i, dialogue_seed(SEED + 1, i, 0), set()) for i in range(len(FAMILIES))]
    assert [g.ordinal for g in go] != [g.ordinal for g in ga[: len(FAMILIES)]]


def test_dry_run_reports_every_pool_and_flags_shortfalls() -> None:
    from missionstate.dataset.allocation import WARN_HEADROOM_RATIO, dry_run, enumerate_pool

    d = dry_run(SEED, 4 * len(FAMILIES), FAMILIES)
    assert d.ok and d.first_turn_duplicates == 0
    assert sum(p.required for p in d.pools) == 4 * len(FAMILIES)
    for p in d.pools:
        assert p.valid >= p.allocated + p.skipped + p.unused - 0 and p.headroom_count >= 0
        assert p.status in {"PASS", "WARN"} and (p.status == "PASS") == (
            p.headroom_ratio >= WARN_HEADROOM_RATIO
        )
    short = dry_run(SEED, 300, ("declaration_and_alias",))
    assert not short.ok and short.failed
    # exact post-dedup enumeration on a small pool: valid >= distinct keys > 0
    n, distinct = enumerate_pool("declaration_and_alias", Split.TRAIN, (False, False))
    assert 0 < distinct <= n == 16 * 6


def test_ood_lexical_is_grounded_in_the_rendered_utterance(
    records: list[DialogueRecord],
) -> None:
    """DEC-052: the label follows the rendered surface, never the drawn candidate."""
    from missionstate.dataset.world import rendered_held_words

    labelled = 0
    for r in records:
        for t in r.turns:
            held = rendered_held_words(t.realization.utterance)
            ood = Category.OOD_LEXICAL in t.annotations.categories
            assert ood == bool(held) == (t.realization.lexicon_pool == "held_out")
            labelled += ood
    assert labelled  # the fixture does contain genuine OOD turns


def test_drawn_but_unrendered_held_word_is_not_ood() -> None:
    """The exact regression: a held-out verb drawn for a template that prints the task
    noun ("Next up, X needs an inspection.") must stay core."""
    from missionstate.dataset.world import rendered_held_words

    assert rendered_held_words("Next up, Sector 35 needs an inspection.") == ()
    assert rendered_held_words("Take a look at Zone K.") == ("take a look at",)
    assert rendered_held_words("Survey Zone A.") == ()


def test_articles_agree_with_the_following_word() -> None:
    from missionstate.dataset.realization import with_article

    assert with_article("inspection") == "an inspection"
    assert with_article("survey") == "a survey"
    assert with_article("hour") == "an hour"
    assert with_article("unit") == "a unit"  # long u
    assert with_article("") == ""
    for noun in ("zone", "route", "structure", "waypoint"):
        assert with_article(noun).startswith("a ")


def test_no_utterance_has_a_wrong_article(records: list[DialogueRecord]) -> None:
    import re

    for r in records:
        for t in r.turns:
            u = t.realization.utterance.lower()
            assert not re.search(r"\ba [aeio]\w", u), t.realization.utterance
            assert not re.search(r"\ban [bcdfgjklmpqrstvwxz]\w", u), t.realization.utterance


def test_ood_pattern_matches_its_template_signature(records: list[DialogueRecord]) -> None:
    from missionstate.dataset import realization as rz

    for r in records:
        for t in r.turns:
            tpl = rz.BY_ID[t.realization.template_id]
            assert rz.matches_pattern(tpl, t.realization.utterance)
            assert (Category.OOD_PATTERN in t.annotations.categories) == (tpl.pool == "held_out")
    assert not rz.matches_pattern(rz.BY_ID["add.direct.1"], "Completely different wording?")


def test_validator_rejects_ungrounded_ood_labels(records: list[DialogueRecord]) -> None:
    """Hand-tampered labels must fail the new `ood_grounding` hard check."""
    rec, turn = next(
        (r, t)
        for r in records
        if r.split is Split.TEST
        for t in r.turns
        if Category.OOD_LEXICAL not in t.annotations.categories
    )
    bad = turn.model_copy(
        update={
            "annotations": turn.annotations.model_copy(
                update={"categories": (*turn.annotations.categories, Category.OOD_LEXICAL)}
            ),
            "realization": turn.realization.model_copy(update={"lexicon_pool": "held_out"}),
        }
    )
    tampered = rec.model_copy(update={"turns": tuple(bad if t is turn else t for t in rec.turns)})
    issues = validate([tampered]).issues
    assert "ood_grounding" in {i.check for i in issues}
