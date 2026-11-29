"""Automatic dataset validation (STEP 7) - three separated chains (DEC-037).

HARD checks (any failure = the example is invalid):
  A. schema validity, state-version / reference / id integrity, label consistency,
     exact duplicates, split/seed/template/lexicon leakage;
  B. **gold execution replay**: the stored gold ``UpdateRequest`` executed by the
     engine + validator from the stored previous state must reproduce the stored
     verdict, conflicts, diff and state. (Gold intent is the step spec; the engine
     only executes it - this check proves the stored execution is faithful.)

MEASUREMENTS (reported, never pass/fail; ``context/`` and the rule interpreter are
systems under evaluation, not sources of truth):
  C. **resolver agreement**: gold raw ``TurnSemantic`` -> ContextResolver -> predicted
     request, compared with the independent gold request (clarification wording
     excluded); then engine + validator -> replayed state vs expected state.
  D. **text replay**: utterance -> RuleBasedInterpreter -> resolver -> engine ->
     validator -> replayed state vs expected state (baseline B0).
  E. near-duplicate policy (``NearDuplicatePolicy``), template/category
     distributions, entity overlap.
"""

import hashlib
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field, replace
from typing import Literal

from pydantic import ValidationError

from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset import realization as rz
from missionstate.dataset.allocation import FirstTurnAllocator, Grant
from missionstate.dataset.generator import (
    GENERATOR_VERSION,
    build_dialogue,
    dialogue_seed,
    split_for,
    validator_for,
)
from missionstate.dataset.schema import (
    Category,
    DatasetExample,
    DatasetManifest,
    DialogueRecord,
    HardSet,
    PolicyConfig,
    Split,
)
from missionstate.dataset.world import LEXICON, all_names, rendered_held_words
from missionstate.parsing import ParserError, RuleBasedInterpreter
from missionstate.schema.enums import ConflictType, TransitionOutcome, ValidationOutcome
from missionstate.schema.mission_state import MissionState
from missionstate.schema.transition import TransitionResult
from missionstate.schema.update import UpdateRequest
from missionstate.state import apply

RESOLVER = ContextResolver()
RULES = RuleBasedInterpreter()

_HARD_MAP = {
    Category.AMBIGUITY: HardSet.COREFERENCE_AMBIGUITY,
    Category.LONG_DIALOGUE: HardSet.LONG_CONTEXT,
    Category.OOD_LEXICAL: HardSet.UNSEEN_LEXICAL,
    Category.OOD_PATTERN: HardSet.UNSEEN_PATTERN,
    Category.COMPOUND: HardSet.COMPOUND,
    Category.CONFLICTING_CONSTRAINT: HardSet.CONTRADICTION,
    Category.TEMPORAL_REFERENCE: HardSet.TEMPORAL,
    Category.PRIORITY_UPDATE: HardSet.PRIORITY,
    Category.UNSUPPORTED: HardSet.UNSUPPORTED,
    Category.CLARIFICATION_CONTINUATION: HardSet.CLARIFICATION_CONTINUATION,
}


@dataclass
class Issue:
    check: str
    example_id: str
    detail: str


@dataclass
class Disagreement:
    example_id: str
    utterance: str
    stage: Literal["request", "state", "parser"]
    detail: str


@dataclass
class ValidationReport:
    dialogues: int = 0
    turns: int = 0
    issues: list[Issue] = field(default_factory=list)
    # C. resolver agreement (gold raw turn -> resolver)
    resolver_request_agree: int = 0
    resolver_state_agree: int = 0
    resolver_total: int = 0
    resolver_disagreements: list[Disagreement] = field(default_factory=list)
    # D. text replay (rule interpreter)
    text_replay_agree: int = 0
    text_replay_total: int = 0
    text_replay_disagreements: list[Disagreement] = field(default_factory=list)
    # E. distributions / leakage
    realization_leakage: list[tuple[str, str]] = field(default_factory=list)
    semantic_overlap_ok: int = 0
    entity_overlap: dict[str, list[str]] = field(default_factory=dict)
    template_counts: Counter[str] = field(default_factory=Counter)
    category_counts: Counter[str] = field(default_factory=Counter)
    category_by_split: dict[str, Counter[str]] = field(default_factory=dict)
    hard_set_counts: Counter[str] = field(default_factory=Counter)
    hard_set_unique_turns: int = 0
    hard_set_test_turns: int = 0
    hard_set_pairs: Counter[str] = field(default_factory=Counter)
    hard_set_matrix: dict[str, Counter[str]] = field(default_factory=dict)  # symmetric; diag = size
    conflict_type_counts: dict[str, Counter[str]] = field(default_factory=dict)  # split -> type
    outcome_counts: Counter[str] = field(default_factory=Counter)
    family_counts: dict[str, Counter[str]] = field(default_factory=dict)
    missing_categories: list[str] = field(default_factory=list)
    reproducibility_checked: int = 0

    @property
    def ok(self) -> bool:
        return not self.issues

    def by_check(self) -> Counter[str]:
        return Counter(i.check for i in self.issues)


# --- near-duplicate policy (DEC-038) ---------------------------------------------------


# Every designator of every split (longest first; normalized like utterances), so the
# entity-masked shape is independent of which pool a split draws from.
_ENTITY_RE = re.compile(
    r"\b("
    + "|".join(
        re.escape(re.sub(r"[^a-z0-9 ]", "", n.lower()))
        for n in sorted({x for s in Split for x in all_names(s)}, key=len, reverse=True)
    )
    + r")\b"
)


class NearDuplicatePolicy:
    """Distinguishes acceptable semantic overlap from genuine realization leakage.

    * ``exact``            - same normalized utterance, same canonical request and same
                             context state -> **invalid** (hard check).
    * ``realization leak`` - a TEST utterance from a held-out template/lexicon whose
                             entity-masked *shape* also occurs in TRAIN -> **leakage**
                             (its novelty label would be false).
    * ``semantic overlap`` - a TEST utterance from core templates/lexicon sharing a
                             shape with TRAIN -> **acceptable**: it is the seen-pattern
                             condition by design; the gold structure still differs.
    """

    @staticmethod
    def normalize(text: str) -> str:
        return re.sub(r"[^a-z0-9 ]", "", text.lower()).strip()

    @staticmethod
    def shape(text: str) -> str:
        t = NearDuplicatePolicy.normalize(text)
        t = _ENTITY_RE.sub("ENT", t)
        t = re.sub(r"\buav\d+\b", "RES", t)
        return t


def canonical_request(r: UpdateRequest) -> UpdateRequest:
    """Request equality modulo non-semantic fields (DEC-037):

    * clarification *wording* is not a label;
    * auxiliary ids the engine assigns itself (``temporal_id``, ``dependency_id``) are
      not semantic - gold pre-assigns them for readability, the resolver leaves them
      to the engine; both yield the same state.
    """
    p = r.payload
    payload = p.model_copy(
        update={
            "new_temporal": tuple(
                n.model_copy(update={"temporal_id": None}) for n in p.new_temporal
            ),
            "new_dependencies": tuple(
                n.model_copy(update={"dependency_id": None}) for n in p.new_dependencies
            ),
        }
    )
    return r.model_copy(update={"clarification": None, "payload": payload})


def execute(
    state: MissionState, request: UpdateRequest, policy: PolicyConfig | None = None
) -> TransitionResult:
    """Execute with the validator configured by the dialogue's recorded policy."""
    return apply(state, request, validator=validator_for(policy or PolicyConfig()))


def _resync(session: SessionContext, expected: MissionState) -> SessionContext:
    """Continue measuring later turns from the expected state (errors do not cascade)."""
    return replace(session, state=expected) if session.state != expected else session


def validate(
    records: list[DialogueRecord], manifest: DatasetManifest | None = None
) -> ValidationReport:
    rep = ValidationReport(dialogues=len(records), turns=sum(len(r.turns) for r in records))
    seen_seeds: dict[int, str] = {}
    exact: dict[str, str] = {}
    shapes: dict[str, list[tuple[str, Split, bool]]] = defaultdict(list)
    entities_by_split: dict[Split, set[str]] = defaultdict(set)
    ndp = NearDuplicatePolicy()

    # Reproducibility (DEC-051): first turns are allocated without replacement, so a
    # dialogue is regenerated from its seed PLUS the allocator state replayed over every
    # earlier dialogue (and every earlier re-seed attempt) in schedule order.
    grants: dict[str, Grant] = {}
    if manifest is not None and manifest.schedule:
        try:
            alloc = FirstTurnAllocator(manifest.master_seed, tuple(manifest.schedule))
            grants = {rec.dialogue_id: g for rec, g in alloc.replay(records)}
        except Exception as err:  # exhausted pool / radix drift: reported per record below
            rep.issues.append(Issue("reproducibility", "allocator", str(err)[:200]))

    for rec in records:
        try:
            DialogueRecord.model_validate_json(rec.model_dump_json())
        except ValidationError as err:
            rep.issues.append(Issue("schema", rec.dialogue_id, str(err)[:200]))
            continue
        if rec.generation_seed in seen_seeds:
            other = seen_seeds[rec.generation_seed]
            rep.issues.append(Issue("seed_leakage", rec.dialogue_id, f"seed shared with {other}"))
        seen_seeds[rec.generation_seed] = rec.dialogue_id
        if [s.state_version for s in rec.states] != list(range(len(rec.states))):
            rep.issues.append(Issue("state_versions", rec.dialogue_id, "states are not 0..n"))
        for e in rec.states[-1].spatial_entities:
            entities_by_split[rec.split].add(e.name)

        schedule = tuple(manifest.schedule) if manifest and manifest.schedule else None
        sc = rec.scenario
        if schedule and split_for(sc.schedule_index, schedule) is not rec.split:
            rep.issues.append(Issue("split_math", rec.dialogue_id, "split != SPLIT_PATTERN[round]"))
        if schedule and sc.schedule_round != sc.schedule_index // len(schedule):
            rep.issues.append(Issue("split_math", rec.dialogue_id, "round mismatch"))
        if manifest is not None and schedule:
            expected_seed = dialogue_seed(manifest.master_seed, sc.schedule_index, sc.seed_attempt)
            if expected_seed != sc.generation_seed:
                rep.issues.append(
                    Issue("reproducibility", rec.dialogue_id, "seed != f(master, index, attempt)")
                )
            grant = grants.get(rec.dialogue_id)
            again = build_dialogue(
                sc.generation_seed,
                sc.schedule_index,
                sc.policy,
                schedule,
                sc.seed_attempt,
                oracle=grant.oracle() if grant else None,
            )
            rep.reproducibility_checked += 1
            if again != rec:
                rep.issues.append(Issue("reproducibility", rec.dialogue_id, "regeneration differs"))
        rep.family_counts.setdefault(rec.split.value, Counter())[sc.scenario_family] += 1
        r_session = SessionContext.start(rec.states[0].mission_id)
        t_session = SessionContext.start(rec.states[0].mission_id)
        for ex in rec.turns:
            g = ex.gold
            before = rec.state(g.state_before_version)
            expected = rec.state(g.state_after_version)
            utt = ex.realization.utterance
            rep.template_counts[ex.realization.template_id] += 1
            rep.outcome_counts[f"{g.resolution.value}/{g.transition.value}"] += 1
            for c in ex.annotations.categories:
                rep.category_counts[c.value] += 1
                rep.category_by_split.setdefault(ex.split.value, Counter())[c.value] += 1
            hs = ex.annotations.hard_sets
            for h in hs:
                rep.hard_set_counts[h.value] += 1
            if ex.split is Split.TEST:
                rep.hard_set_test_turns += 1
                if hs:
                    rep.hard_set_unique_turns += 1
                for i, a in enumerate(hs):
                    rep.hard_set_matrix.setdefault(a.value, Counter())[a.value] += 1
                    for b in hs[i + 1 :]:
                        rep.hard_set_pairs[f"{a.value}+{b.value}"] += 1
                        rep.hard_set_matrix.setdefault(a.value, Counter())[b.value] += 1
                        rep.hard_set_matrix.setdefault(b.value, Counter())[a.value] += 1
            elif hs:
                rep.issues.append(Issue("hard_set_labels", ex.example_id, "hard set outside test"))
            for ct in ex.gold.conflict_types:
                rep.conflict_type_counts.setdefault(ex.split.value, Counter())[ct.value] += 1
            if ex.split is Split.TEST:
                expected_hs = tuple(
                    dict.fromkeys(_HARD_MAP[c] for c in ex.annotations.categories if c in _HARD_MAP)
                )
                if tuple(hs) != expected_hs:
                    rep.issues.append(
                        Issue("hard_set_labels", ex.example_id, "hard sets != f(categories)")
                    )

            # --- A. structural / label / leakage --------------------------------------
            _structural_checks(rep, rec, ex, before, expected)
            ctx_sig = before.model_copy(
                update={"mission_id": "M", "metadata": rec.state(0).metadata}
            ).model_dump_json()
            sig = f"{ndp.normalize(utt)}|{g.request.model_dump_json()}|{ctx_sig}"
            if sig in exact:
                rep.issues.append(Issue("duplicate", ex.example_id, f"duplicate of {exact[sig]}"))
            exact[sig] = ex.example_id
            held = "held_out" in (ex.realization.template_pool, ex.realization.lexicon_pool)
            shapes[ndp.shape(utt)].append((ex.example_id, ex.split, held))

            # --- B. gold execution replay (hard) -----------------------------------
            result = execute(before, g.request, rec.policy)
            if (result.validation, result.outcome) != (g.resolution, g.transition):
                rep.issues.append(
                    Issue(
                        "gold_execution_outcome",
                        ex.example_id,
                        f"{result.validation}/{result.outcome}",
                    )
                )
            if tuple(c.type for c in result.conflicts) != g.conflict_types:
                rep.issues.append(
                    Issue("gold_execution_conflicts", ex.example_id, "conflicts differ")
                )
            if result.state_after != expected:
                rep.issues.append(
                    Issue("gold_execution_state", ex.example_id, "state not reproduced")
                )
            if result.diff != g.diff:
                rep.issues.append(Issue("gold_execution_diff", ex.example_id, "diff differs"))

            # --- C. resolver agreement (measurement) ---------------------------------
            rep.resolver_total += 1
            resolution = RESOLVER.resolve(g.turn_semantic, r_session)
            pred = resolution.request
            same_request = canonical_request(pred) == canonical_request(g.request)
            if same_request:
                rep.resolver_request_agree += 1
            else:
                rep.resolver_disagreements.append(
                    Disagreement(
                        ex.example_id, utt, "request",
                        f"pred {pred.operation.value}/{pred.resolution.value} "
                        f"vs gold {g.request.operation.value}/{g.request.resolution.value}",
                    )
                )  # fmt: skip
            r_res = execute(r_session.state, pred, rec.policy)
            if r_res.state_after == expected:
                rep.resolver_state_agree += 1
            elif same_request:
                rep.resolver_disagreements.append(
                    Disagreement(ex.example_id, utt, "state", "same request, different state")
                )
            r_session = _resync(
                resolution.session.observe(r_res, resolution.referenced, utterance=utt), expected
            )

            # --- D. text replay via the rule interpreter (diagnostic) -------------------
            rep.text_replay_total += 1
            try:
                turn = RULES.interpret(utt, ex.turn_id, t_session.interpretation_context())
                r2 = RESOLVER.resolve(turn, t_session)
                res2 = execute(t_session.state, r2.request, rec.policy)
                t_session = r2.session.observe(res2, r2.referenced, utterance=utt)
                ok = res2.state_after == expected and (res2.validation, res2.outcome) == (
                    g.resolution, g.transition,
                )  # fmt: skip
                if ok:
                    rep.text_replay_agree += 1
                else:
                    rep.text_replay_disagreements.append(
                        Disagreement(
                            ex.example_id,
                            utt,
                            "state",
                            f"{res2.validation.value}/{res2.outcome.value}",
                        )
                    )
            except ParserError as err:
                rep.text_replay_disagreements.append(
                    Disagreement(ex.example_id, utt, "parser", str(err)[:80])
                )
            t_session = _resync(t_session, expected)

    # --- E. cross-dialogue ------------------------------------------------------------
    for shape, members in shapes.items():
        in_train = any(s is Split.TRAIN for _, s, _ in members)
        held_test = [m for m, s, h in members if s is Split.TEST and h]
        core_test = [m for m, s, h in members if s is Split.TEST and not h]
        if in_train and held_test:
            rep.realization_leakage.append((shape, ", ".join(held_test[:4])))
        if in_train and core_test:
            rep.semantic_overlap_ok += len(core_test)
    held_ids = {tt.id for tt in rz.TEMPLATES if tt.pool == "held_out"}
    held_words = {w for _, held in LEXICON.values() for w in held} - {
        w for core, _ in LEXICON.values() for w in core
    }
    for rec in records:
        if rec.split is Split.TRAIN:
            for ex in rec.turns:
                if ex.realization.template_id in held_ids:
                    rep.issues.append(
                        Issue("template_disjointness", ex.example_id, ex.realization.template_id)
                    )
                low = f" {ndp.normalize(ex.realization.utterance)} "
                for w in held_words:
                    if f" {w} " in low:
                        rep.issues.append(Issue("lexical_disjointness", ex.example_id, w))
    if manifest is not None:
        if manifest.template_registry_hash != rz.registry_hash():
            rep.issues.append(
                Issue("manifest_hash", "manifest", "template registry hash differs from code")
            )
        lex_hash = hashlib.sha256(repr(sorted(LEXICON.items())).encode()).hexdigest()[:16]
        if manifest.lexicon_hash != lex_hash:
            rep.issues.append(Issue("manifest_hash", "manifest", "lexicon hash differs from code"))
        if manifest.generator_version != GENERATOR_VERSION:
            rep.issues.append(
                Issue("manifest_hash", "manifest", "generator version differs from code")
            )
        if manifest.dialogues != len(records) or manifest.turns != rep.turns:
            rep.issues.append(Issue("manifest_hash", "manifest", "counts differ"))
    for sa, sb in ((Split.TRAIN, Split.DEV), (Split.TRAIN, Split.TEST), (Split.DEV, Split.TEST)):
        overlap = sorted(entities_by_split.get(sa, set()) & entities_by_split.get(sb, set()))
        if overlap:
            rep.entity_overlap[f"{sa.value}/{sb.value}"] = overlap
    for cat in Category:
        if rep.category_counts[cat.value] == 0:
            rep.missing_categories.append(cat.value)
    return rep


def _structural_checks(
    rep: ValidationReport,
    rec: DialogueRecord,
    ex: DatasetExample,
    before: MissionState,
    expected: MissionState,
) -> None:
    g = ex.gold
    eid = ex.example_id
    if str(g.gold_source) != "step":  # Literal-typed; guards hand-edited files
        rep.issues.append(Issue("gold_source", eid, str(g.gold_source)))
    if ex.split is not rec.split:
        rep.issues.append(Issue("split_integrity", eid, "turn split != dialogue split"))
    if ex.realization.template_pool == "held_out" and ex.split is not Split.TEST:
        rep.issues.append(Issue("template_leakage", eid, "held-out template outside test"))
    if ex.realization.lexicon_pool == "held_out" and ex.split is not Split.TEST:
        rep.issues.append(Issue("lexicon_leakage", eid, "held-out lexicon outside test"))
    # --- surface grounding of the OOD labels (DEC-052) ---------------------------------
    utterance = ex.realization.utterance
    held_rendered = rendered_held_words(utterance)
    lex_ood = ex.realization.lexicon_pool == "held_out"
    if Category.OOD_LEXICAL in ex.annotations.categories and not held_rendered:
        rep.issues.append(
            Issue("ood_grounding", eid, "ood_lexical but no held-out word in the utterance")
        )
    if lex_ood != bool(held_rendered):
        rep.issues.append(
            Issue(
                "ood_grounding",
                eid,
                f"lexicon_pool={ex.realization.lexicon_pool} vs rendered {held_rendered}",
            )
        )
    if (Category.OOD_LEXICAL in ex.annotations.categories) != lex_ood:
        rep.issues.append(Issue("ood_grounding", eid, "ood_lexical != (lexicon_pool == held_out)"))
    template = rz.BY_ID.get(ex.realization.template_id)
    if template is None:
        rep.issues.append(
            Issue("ood_grounding", eid, f"unknown template {ex.realization.template_id}")
        )
    else:
        if template.pool != ex.realization.template_pool:
            rep.issues.append(Issue("ood_grounding", eid, "template_pool != registry pool"))
        if not rz.matches_pattern(template, utterance):
            rep.issues.append(Issue("ood_grounding", eid, "utterance does not match its template"))
        pat_ood = Category.OOD_PATTERN in ex.annotations.categories
        if pat_ood != (template.pool == "held_out"):
            rep.issues.append(Issue("ood_grounding", eid, "ood_pattern != held-out template"))
    if g.resolution is ValidationOutcome.INVALID_REQUEST and not g.conflict_types:
        rep.issues.append(Issue("conflict_labels", eid, "INVALID_REQUEST without conflicts"))
    if g.resolution is ValidationOutcome.VALID and g.conflict_types:
        rep.issues.append(Issue("conflict_labels", eid, "VALID with conflicts"))
    if g.transition is TransitionOutcome.COMMITTED and g.diff.is_empty:
        rep.issues.append(Issue("conflict_labels", eid, "COMMITTED with empty diff"))
    if (
        g.transition is not TransitionOutcome.COMMITTED
        and expected.state_version != before.state_version
    ):
        rep.issues.append(Issue("conflict_labels", eid, "non-committed turn changed version"))
    cats = set(ex.annotations.categories)
    if Category.CONFLICTING_CONSTRAINT in cats and g.resolution is ValidationOutcome.VALID:
        rep.issues.append(Issue("category_labels", eid, "conflicting_constraint but VALID"))
    if Category.AMBIGUITY in cats and g.resolution is not ValidationOutcome.NEEDS_CLARIFICATION:
        rep.issues.append(Issue("category_labels", eid, "ambiguity but not NEEDS_CLARIFICATION"))
    if Category.UNSUPPORTED in cats and g.resolution is not ValidationOutcome.UNSUPPORTED_REQUEST:
        rep.issues.append(Issue("category_labels", eid, "unsupported but not UNSUPPORTED_REQUEST"))
    ids = {t.task_id for t in expected.tasks} | {c.constraint_id for c in expected.constraints}
    ids |= {e.entity_id for e in expected.spatial_entities}
    ids |= {r.resource_id for r in expected.resources}
    for ref in g.references:
        if ref.resolved_id is not None and ref.resolved_id not in ids:
            rep.issues.append(Issue("reference_integrity", eid, f"{ref.resolved_id} not in state"))
    for ent in g.entities:
        if ent.entity_id is not None and ent.entity_id not in ids:
            rep.issues.append(Issue("reference_integrity", eid, f"{ent.entity_id} not in state"))


def report_markdown(rep: ValidationReport) -> str:
    lines = [
        "# Automatic validation",
        "",
        f"- dialogues: {rep.dialogues}, turns: {rep.turns}",
        f"- hard-check issues: **{len(rep.issues)}** {dict(rep.by_check()) or ''}",
        "- gold execution replay: hard checks `gold_execution_*` (0 issues = every stored "
        "state/diff/verdict reproduced by executing the step's gold request)",
        f"- resolver agreement with step gold (measurement): request "
        f"{rep.resolver_request_agree}/{rep.resolver_total}, state "
        f"{rep.resolver_state_agree}/{rep.resolver_total}",
        f"- text replay via rule interpreter (diagnostic B0): "
        f"{rep.text_replay_agree}/{rep.text_replay_total}",
        f"- realization leakage (held-out test shape seen in train): "
        f"{len(rep.realization_leakage)}",
        f"- acceptable semantic overlap (core-pattern test turns sharing a shape with train): "
        f"{rep.semantic_overlap_ok}",
        f"- entity-name overlap (train/dev, train/test, dev/test): {rep.entity_overlap or 'none'}",
        f"- categories with zero examples: {rep.missing_categories or 'none'}",
        "",
    ]
    lines += ["## Outcomes", ""] + [f"- {k}: {v}" for k, v in sorted(rep.outcome_counts.items())]
    lines += ["", "## Families by split", ""]
    for split, c in sorted(rep.family_counts.items()):
        lines.append(f"- {split}: " + ", ".join(f"{f}={n}" for f, n in sorted(c.items())))
    lines += ["", "## Hard sets (test): membership counts vs unique turns", ""]
    lines += [
        f"- test turns: {rep.hard_set_test_turns}; turns in >=1 hard set: "
        f"{rep.hard_set_unique_turns}; memberships: {sum(rep.hard_set_counts.values())}",
        f"- reproducibility: {rep.reproducibility_checked} dialogues regenerated from seed",
    ]
    lines += [f"- {k}: {v}" for k, v in sorted(rep.hard_set_counts.items())]
    if rep.hard_set_matrix:
        names = [h.value for h in HardSet if h.value in rep.hard_set_matrix]
        short = {n: n.removeprefix("hard_") for n in names}
        lines += [
            "",
            "### Co-membership matrix (test turns; diagonal = membership count)",
            "",
            "| | " + " | ".join(short[n] for n in names) + " |",
            "|---|" + "---|" * len(names),
        ]
        for a in names:
            row = rep.hard_set_matrix.get(a, Counter())
            lines.append(f"| {short[a]} | " + " | ".join(str(row.get(b, 0)) for b in names) + " |")
    lines += ["", "## Conflict types by split (contract has 8)", ""]
    all_ct = Counter[str]()
    for c in rep.conflict_type_counts.values():
        all_ct.update(c)
    missing = [c.value for c in ConflictType if c.value not in all_ct]
    lines.append(f"- covered: {len(all_ct)}/{len(ConflictType)}; missing: {missing or 'none'}")
    for split, c in sorted(rep.conflict_type_counts.items()):
        lines.append(f"- {split}: " + ", ".join(f"{k}={n}" for k, n in sorted(c.items())))
    lines += ["", "## Categories (all / by split)", ""]
    for cat, n in sorted(rep.category_counts.items()):
        per = ", ".join(f"{s}={c.get(cat, 0)}" for s, c in sorted(rep.category_by_split.items()))
        lines.append(f"- {cat}: {n} ({per})")
    lines += ["", "## Templates", ""] + [
        f"- {k}: {v}" for k, v in sorted(rep.template_counts.items())
    ]
    if rep.issues:
        lines += ["", "## Issues", ""]
        lines += [f"- [{i.check}] {i.example_id}: {i.detail}" for i in rep.issues[:50]]
    if rep.resolver_disagreements:
        lines += ["", "## Resolver disagreements with step gold (measurement)", ""]
        lines += [
            f"- {d.example_id} [{d.stage}] {d.utterance!r}: {d.detail}"
            for d in rep.resolver_disagreements[:60]
        ]
    if rep.text_replay_disagreements:
        lines += ["", "## Text-replay disagreements (diagnostic)", ""]
        lines += [
            f"- {d.example_id} [{d.stage}] {d.utterance!r}: {d.detail}"
            for d in rep.text_replay_disagreements[:60]
        ]
    if rep.realization_leakage:
        lines += ["", "## Realization leakage", ""]
        lines += [f"- `{s}` ({ids})" for s, ids in rep.realization_leakage[:40]]
    return "\n".join(lines) + "\n"
