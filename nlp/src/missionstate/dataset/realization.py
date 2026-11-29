"""Controlled template realization (STEP 3).

A ``Template`` turns a step's slots into one utterance. Every template has an
id, a linguistic ``form``, and a ``pool``: ``core`` templates may appear in any
split; ``held_out`` templates are used **only** for the test split (the
"unseen wording pattern" hard set). Slot words come from the split's lexicon
pool, so lexical and pattern novelty are controlled independently.

Templates never add, drop or reorder semantic content; they are explicit
surface forms of exactly the step they realize.
"""

import hashlib
import json
import re
from dataclasses import dataclass

from missionstate.dataset.schema import RealizationForm as F
from missionstate.dataset.schema import Split

_VOWEL_SOUND = re.compile(r"^(?:[aeio]|u(?![nrt]i)|h(?:our|onest|eir))", re.IGNORECASE)


def article(noun: str) -> str:
    """Indefinite article for ``noun`` by its initial sound: "an inspection", "a survey",
    "a unit" (long u), "an hour" (silent h). Used wherever a template puts an article in
    front of a variable slot, instead of hardcoding one spelling (DEC-052)."""
    return "an" if _VOWEL_SOUND.match(noun.strip()) else "a"


def with_article(noun: str) -> str:
    return f"{article(noun)} {noun}" if noun else ""


@dataclass(frozen=True)
class Template:
    id: str
    step_type: str
    form: F
    pattern: str
    pool: str = "core"  # core | held_out

    @property
    def requires(self) -> tuple[str, ...]:
        """Slots the pattern needs to be non-empty (``*_sfx`` slots may be empty)."""
        return tuple(s for s in re.findall(r"{(\w+)}", self.pattern) if not s.endswith("_sfx"))

    def render(self, slots: dict[str, str]) -> str:
        text = self.pattern.format(**slots)
        return text[0].upper() + text[1:]


T = Template
TEMPLATES: tuple[Template, ...] = (
    # ---- AddTask: {verb} {target} [{role_sfx}] [{priority}] [{temporal_sfx}] ------------------
    T("add.direct.1", "AddTask", F.DIRECT, "{verb} {target}{role_sfx}{temporal_sfx}."),
    T("add.direct.2", "AddTask", F.DIRECT, "Please {verb} {target}{role_sfx}{temporal_sfx}."),
    T("add.conv.1", "AddTask", F.CONVERSATIONAL, "Also, {verb} {target}{role_sfx}{temporal_sfx}."),
    T(
        "add.conv.2",
        "AddTask",
        F.CONVERSATIONAL,
        "I want you to {verb} {target}{role_sfx}{temporal_sfx}.",
    ),
    T("add.ellip.1", "AddTask", F.ELLIPTICAL, "{target}: {verb}{temporal_sfx}."),
    T("add.temporal.1", "AddTask", F.TEMPORAL, "{verb} {target} {temporal}."),
    # AddTask + priority (DEC-051: the binding first-turn space; every template renders the
    # action verb (or its noun), the target and the priority form - no semantics dropped)
    T("add.compound.1", "AddTask", F.COMPOUND, "{verb} {target} and make it {priority}."),
    T("add.compound.2", "AddTask", F.COMPOUND, "{verb} {target} and put it {priority_short}."),
    T("add.compound.3", "AddTask", F.COMPOUND, "{verb} {target}; treat it as {priority}."),
    T("add.compound.4", "AddTask", F.COMPOUND, "Put the {target} {noun} {priority_short}."),
    T("add.compound.5", "AddTask", F.COMPOUND, "{priority}: {verb} {target}."),
    T("add.compound.6", "AddTask", F.COMPOUND, "Make {target} {priority} - {verb} it."),
    T(
        "add.held.1",
        "AddTask",
        F.CONVERSATIONAL,
        "Next up, {target} needs {a_noun}{temporal_sfx}.",
        "held_out",
    ),
    T(
        "add.held.2",
        "AddTask",
        F.ELLIPTICAL,
        "{target}, {verb} it{role_sfx}{temporal_sfx}.",
        "held_out",
    ),
    T(
        "add.held.3",
        "AddTask",
        F.DIRECT,
        "Go ahead and {verb} {target}{role_sfx}{temporal_sfx}.",
        "held_out",
    ),
    T(
        "add.held.4",
        "AddTask",
        F.CONVERSATIONAL,
        "One more thing - {verb} {target}{role_sfx}{temporal_sfx}.",
        "held_out",
    ),
    T(
        "add.held.compound",
        "AddTask",
        F.COMPOUND,
        "New task: {verb} {target}, {priority_short}.",
        "held_out",
    ),
    T(
        "add.held.compound2",
        "AddTask",
        F.COMPOUND,
        "{verb} {target}; that one is {priority}.",
        "held_out",
    ),
    T(
        "add.held.compound3",
        "AddTask",
        F.COMPOUND,
        "{verb} {target} and rank it {priority_short}.",
        "held_out",
    ),
    T(
        "add.held.compound4",
        "AddTask",
        F.COMPOUND,
        "{target} goes {priority_short} - {verb} it.",
        "held_out",
    ),
    # ---- AddTaskRTB: return_to_base ({verb} = return to / come back to) -----------------------
    T("rtb.direct.1", "AddTaskRTB", F.DIRECT, "{verb} {target}{temporal_sfx}."),
    T(
        "rtb.conv.1",
        "AddTaskRTB",
        F.CONVERSATIONAL,
        "When that is done, {verb} {target}{temporal_sfx}.",
    ),
    T("rtb.held.1", "AddTaskRTB", F.DIRECT, "Then {verb} {target}{temporal_sfx}.", "held_out"),
    T(
        "rtb.held.2",
        "AddTaskRTB",
        F.CONVERSATIONAL,
        "Afterwards, {verb} {target}{temporal_sfx}.",
        "held_out",
    ),
    T("rtb.held.3", "AddTaskRTB", F.ELLIPTICAL, "{target}, {verb} it{temporal_sfx}.", "held_out"),
    # ---- AddTaskTrack / AddTaskDeliver: parameters in the utterance --------------------------
    T("track.direct.1", "AddTaskTrack", F.DIRECT, "{verb} {subject} along {target}{temporal_sfx}."),
    T(
        "track.conv.1",
        "AddTaskTrack",
        F.CONVERSATIONAL,
        "Keep on {subject}: {verb} it along {target}{temporal_sfx}.",
    ),
    T(
        "track.held.1",
        "AddTaskTrack",
        F.DIRECT,
        "{verb} {subject} on {target}{temporal_sfx}.",
        "held_out",
    ),
    T(
        "track.held.2",
        "AddTaskTrack",
        F.CONVERSATIONAL,
        "Stay on {subject} down {target}: {verb} it{temporal_sfx}.",
        "held_out",
    ),
    T(
        "track.held.3",
        "AddTaskTrack",
        F.ELLIPTICAL,
        "{subject} is moving along {target} - {verb} it{temporal_sfx}.",
        "held_out",
    ),
    T(
        "deliver.direct.1",
        "AddTaskDeliver",
        F.DIRECT,
        "{verb} {payload} to {target}{temporal_sfx}.",
    ),
    T(
        "deliver.conv.1",
        "AddTaskDeliver",
        F.CONVERSATIONAL,
        "Get {payload} over to {target}: {verb} it there{temporal_sfx}.",
    ),
    T(
        "deliver.held.1",
        "AddTaskDeliver",
        F.DIRECT,
        "{verb} {payload} at {target}{temporal_sfx}.",
        "held_out",
    ),
    T(
        "deliver.held.2",
        "AddTaskDeliver",
        F.CONVERSATIONAL,
        "Take {payload} to {target} and {verb} it{temporal_sfx}.",
        "held_out",
    ),
    T(
        "deliver.held.3",
        "AddTaskDeliver",
        F.ELLIPTICAL,
        "{payload} to {target}: {verb}.",
        "held_out",
    ),
    # ---- DeclareEntity -----------------------------------------------------------------------
    T("decl.direct.1", "DeclareEntity", F.DIRECT, "Add a new {kind} called {name}."),
    T("decl.conv.1", "DeclareEntity", F.CONVERSATIONAL, "There is a new {kind} called {name}."),
    T("decl.direct.2", "DeclareEntity", F.DIRECT, "Create a new {kind} named {name}."),
    T("decl.direct.3", "DeclareEntity", F.DIRECT, "Register {name} as {a_kind}."),
    T("decl.conv.2", "DeclareEntity", F.CONVERSATIONAL, "Introduce {name} as a new {kind}."),
    T("decl.conv.3", "DeclareEntity", F.CONVERSATIONAL, "Log a new {kind}: {name}."),
    T("decl.held.1", "DeclareEntity", F.DIRECT, "Register a new {kind} named {name}.", "held_out"),
    T("decl.held.2", "DeclareEntity", F.CONVERSATIONAL, "Note a new {kind}: {name}.", "held_out"),
    T("decl.held.3", "DeclareEntity", F.DIRECT, "Define {name} as a new {kind}.", "held_out"),
    T(
        "decl.held.4",
        "DeclareEntity",
        F.CONVERSATIONAL,
        "We have a new {kind}, {name}.",
        "held_out",
    ),
    # ---- SetPriority: {verb} {ref} {priority} ------------------------------------------------
    T("prio.direct.1", "SetPriority", F.DIRECT, "{verb} {ref} {priority}."),
    T("prio.conv.1", "SetPriority", F.CONVERSATIONAL, "Actually, {verb} {ref} {priority}."),
    T("prio.ellip.1", "SetPriority", F.ELLIPTICAL, "{ref} {priority_short}."),
    T("prio.ref.1", "SetPriority", F.REFERENCE, "{verb} {ref} {priority} now."),
    T(
        "prio.held.1",
        "SetPriority",
        F.CONVERSATIONAL,
        "Let us bump {ref} to {priority}.",
        "held_out",
    ),
    T("prio.held.2", "SetPriority", F.ELLIPTICAL, "{ref} - {priority}, please.", "held_out"),
    T(
        "prio.held.3",
        "SetPriority",
        F.DIRECT,
        "{ref} should be {priority} from now on.",
        "held_out",
    ),
    # ---- Retarget ----------------------------------------------------------------------------
    T("move.direct.1", "Retarget", F.REFERENCE, "{verb} {ref} to {target}."),
    T("move.conv.1", "Retarget", F.CONVERSATIONAL, "On second thought, {verb} {ref} to {target}."),
    T("move.held.1", "Retarget", F.REFERENCE, "{ref} should go to {target} instead.", "held_out"),
    T(
        "move.held.2",
        "Retarget",
        F.CONVERSATIONAL,
        "Change of plan: {verb} {ref} over to {target}.",
        "held_out",
    ),
    T("move.held.3", "Retarget", F.ELLIPTICAL, "{ref} - {target} now.", "held_out"),
    # ---- RemoveTask --------------------------------------------------------------------------
    T("rm.direct.1", "RemoveTask", F.DIRECT, "{verb} {ref}."),
    T("rm.conv.1", "RemoveTask", F.CONVERSATIONAL, "Forget it, {verb} {ref}."),
    T(
        "rm.held.1",
        "RemoveTask",
        F.CONVERSATIONAL,
        "We no longer need {ref}; {verb} it.",
        "held_out",
    ),
    T("rm.held.2", "RemoveTask", F.DIRECT, "Please {verb} {ref} entirely.", "held_out"),
    T("rm.held.3", "RemoveTask", F.DIRECT, "Let us {verb} {ref} then.", "held_out"),
    # ---- AddConstraint: {constraint} [{target}] [{temporal}] ---------------------------------
    T("con.direct.1", "AddConstraint", F.DIRECT, "{constraint} {target}."),
    T("con.conv.1", "AddConstraint", F.CONVERSATIONAL, "Important: {constraint} {target}."),
    T("con.global.1", "AddConstraint", F.DIRECT, "{constraint} {temporal}."),
    T("con.global.2", "AddConstraint", F.CONVERSATIONAL, "Heads up: {constraint} {temporal}."),
    T(
        "con.held.1",
        "AddConstraint",
        F.DIRECT,
        "Under no circumstances {constraint_bare} {target}.",
        "held_out",
    ),
    T(
        "con.held.2",
        "AddConstraint",
        F.CONVERSATIONAL,
        "Rule for today: {constraint} {target}.",
        "held_out",
    ),
    T(
        "con.held.3",
        "AddConstraint",
        F.DIRECT,
        "Standing order - {constraint} {target}.",
        "held_out",
    ),
    T(
        "con.held.global",
        "AddConstraint",
        F.DIRECT,
        "Standing order - {constraint} {temporal}.",
        "held_out",
    ),
    T(
        "con.held.global2",
        "AddConstraint",
        F.CONVERSATIONAL,
        "Be advised: {constraint} {temporal}.",
        "held_out",
    ),
    # ---- Override ------------------------------------------------------------------------------
    T("ovr.direct.1", "Override", F.OVERRIDE, "{verb} {ref}."),
    T("ovr.compound.1", "Override", F.OVERRIDE, "{verb} {ref} and {follow}."),
    T("ovr.conv.1", "Override", F.CONVERSATIONAL, "{verb} {ref}; {follow}."),
    T("ovr.held.1", "Override", F.OVERRIDE, "I am {verb_ing} {ref}: {follow}.", "held_out"),
    T("ovr.held.2", "Override", F.OVERRIDE, "{verb} {ref} for now - {follow}.", "held_out"),
    T("ovr.held.3", "Override", F.CONVERSATIONAL, "Right, {verb} {ref}.", "held_out"),
    # ---- NoOp ----------------------------------------------------------------------------------
    T("noop.1", "NoOp", F.DIRECT, "{ok}"),
    T("noop.held.1", "NoOp", F.CONVERSATIONAL, "{ok} Nothing else for now.", "held_out"),
    T("noop.held.2", "NoOp", F.CONVERSATIONAL, "Understood. {ok}", "held_out"),
    T("noop.held.3", "NoOp", F.ELLIPTICAL, "{ok} Stand by.", "held_out"),
    # ---- Answer ------------------------------------------------------------------------------
    T("ans.1", "Answer", F.REFERENCE, "{expr}."),
    T("ans.2", "Answer", F.CONVERSATIONAL, "I mean {expr}."),
    T("ans.held.1", "Answer", F.CONVERSATIONAL, "Sorry - {expr}.", "held_out"),
    T("ans.held.2", "Answer", F.REFERENCE, "{expr}, obviously.", "held_out"),
    T("ans.held.3", "Answer", F.CONVERSATIONAL, "The one I meant is {expr}.", "held_out"),
    # ---- Unsupported ---------------------------------------------------------------------------
    T("unsup.1", "Unsupported", F.DIRECT, "{verb} {target}."),
    T("unsup.held.1", "Unsupported", F.CONVERSATIONAL, "Can you {verb} {target}?", "held_out"),
    T("unsup.held.2", "Unsupported", F.DIRECT, "Please {verb} {target} right away.", "held_out"),
    T(
        "unsup.held.3",
        "Unsupported",
        F.CONVERSATIONAL,
        "I would like you to {verb} {target}.",
        "held_out",
    ),
    # ---- Dependency ----------------------------------------------------------------------------
    T("dep.direct.1", "Dependency", F.DIRECT, "Start {subject} {relation} {other}."),
    T("dep.conv.1", "Dependency", F.CONVERSATIONAL, "Do {subject} only {relation} {other}."),
    T("dep.held.1", "Dependency", F.DIRECT, "{subject} comes {relation} {other}.", "held_out"),
    T(
        "dep.held.2",
        "Dependency",
        F.CONVERSATIONAL,
        "Hold {subject} until {relation} {other} is done.",
        "held_out",
    ),
    T(
        "dep.held.3",
        "Dependency",
        F.DIRECT,
        "Sequence: {other}, then {subject} {relation} it.",
        "held_out",
    ),
    # ---- AssignResource ------------------------------------------------------------------------
    T("res.direct.1", "AssignResource", F.DIRECT, "Assign {resource} with {caps} to {ref}."),
    T("res.conv.1", "AssignResource", F.CONVERSATIONAL, "Use {resource} ({caps}) for {ref}."),
    T(
        "res.held.1",
        "AssignResource",
        F.DIRECT,
        "Put {resource}, carrying {caps}, on {ref}.",
        "held_out",
    ),
    T(
        "res.held.2",
        "AssignResource",
        F.CONVERSATIONAL,
        "Give {ref} to {resource}; it has {caps}.",
        "held_out",
    ),
    T("res.held.3", "AssignResource", F.DIRECT, "{resource} ({caps}) takes {ref}.", "held_out"),
    # ---- SpatialRelation -----------------------------------------------------------------------
    T("rel.direct.1", "SpatialRelation", F.DIRECT, "{subject} is {relation} {obj}."),
    T(
        "rel.held.1",
        "SpatialRelation",
        F.CONVERSATIONAL,
        "Note that {subject} lies {relation} {obj}.",
        "held_out",
    ),
    T(
        "rel.held.2",
        "SpatialRelation",
        F.DIRECT,
        "For reference, {subject} sits {relation} {obj}.",
        "held_out",
    ),
    T("rel.held.3", "SpatialRelation", F.ELLIPTICAL, "{subject}: {relation} {obj}.", "held_out"),
    # ---- SetWindow -----------------------------------------------------------------------------
    T("win.direct.1", "SetWindow", F.TEMPORAL, "Do {ref} {temporal}."),
    T("win.conv.1", "SetWindow", F.TEMPORAL, "Keep {ref} {temporal}."),
    T("win.held.1", "SetWindow", F.TEMPORAL, "Limit {ref} to {temporal_bare}.", "held_out"),
    T("win.held.2", "SetWindow", F.TEMPORAL, "Schedule {ref} {temporal}.", "held_out"),
    T("win.held.3", "SetWindow", F.TEMPORAL, "{ref} runs {temporal}.", "held_out"),
    # ---- TwoTasks (compound creation) --------------------------------------------------------
    T("two.direct.1", "TwoTasks", F.COMPOUND, "{verb1} {target1} and {verb2} {target2}."),
    T("two.conv.1", "TwoTasks", F.COMPOUND, "{verb1} {target1}, then {verb2} {target2}."),
    T(
        "two.held.1",
        "TwoTasks",
        F.COMPOUND,
        "Two jobs: {verb1} {target1}; {verb2} {target2}.",
        "held_out",
    ),
    T(
        "two.held.2",
        "TwoTasks",
        F.COMPOUND,
        "{verb1} {target1} - and {verb2} {target2} as well.",
        "held_out",
    ),
    T(
        "two.held.3",
        "TwoTasks",
        F.COMPOUND,
        "First {verb1} {target1}; after that {verb2} {target2}.",
        "held_out",
    ),
)

# Slots that carry meaning; a template may not omit one that is filled.
SEMANTIC_SLOTS = {
    "verb", "target", "ref", "priority", "temporal", "role", "constraint", "follow", "expr",
    "subject", "other", "obj", "relation", "resource", "caps", "name", "kind",
    "verb1", "verb2", "target1", "target2", "payload",
}  # fmt: skip
COVERS: dict[str, set[str]] = {
    "kind": {"kind", "a_kind"},
    "priority": {"priority", "priority_short"},
    "temporal": {"temporal", "temporal_sfx", "temporal_bare"},
    "role": {"role", "role_sfx"},
    "constraint": {"constraint", "constraint_bare"},
    "verb": {"verb", "noun", "verb_ing", "a_noun"},
}

BY_STEP: dict[str, tuple[Template, ...]] = {}
for _t in TEMPLATES:
    BY_STEP.setdefault(_t.step_type, ())
    BY_STEP[_t.step_type] = (*BY_STEP[_t.step_type], _t)

BY_ID: dict[str, Template] = {t.id: t for t in TEMPLATES}


def matches_pattern(template: Template, utterance: str) -> bool:
    """Does ``utterance`` carry this template's pattern signature (its literal frame with
    every slot free)? Surface grounding for ``ood_pattern`` (DEC-052)."""
    parts = [re.escape(x) for x in re.split(r"{\w+}", template.pattern)]
    body = ".*?".join(parts).replace(re.escape(" "), r"\s*")
    return re.fullmatch(body, utterance.strip(), re.IGNORECASE | re.DOTALL) is not None


def registry_hash() -> str:
    payload = json.dumps([(t.id, t.step_type, t.form.value, t.pattern, t.pool) for t in TEMPLATES])
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


def eligible(
    step_type: str,
    split: Split,
    held_out_pattern: bool,
    slots: dict[str, str],
    form: F | None = None,
) -> tuple[Template, ...]:
    """Templates usable for a step in a split whose required slots are all filled.

    ``held_out`` patterns only in test; falls back to core when none fits.
    """

    def fits(t: Template) -> bool:
        used = set(re.findall(r"{(\w+)}", t.pattern))
        if not all(slots.get(s) for s in t.requires):
            return False
        # never drop semantic content: every filled semantic slot must be rendered
        for key, value in slots.items():
            if not value or key not in SEMANTIC_SLOTS:
                continue
            if not used & COVERS.get(key, {key}):
                return False
        return True

    pool = "held_out" if (held_out_pattern and split is Split.TEST) else "core"
    cands = tuple(t for t in BY_STEP.get(step_type, ()) if t.pool == pool and fits(t))
    if form is not None:
        cands = tuple(t for t in cands if t.form is form) or cands
    if not cands:
        cands = tuple(t for t in BY_STEP.get(step_type, ()) if t.pool == "core" and fits(t))
    if not cands:
        raise ValueError(
            f"no template for {step_type} with slots {sorted(k for k, v in slots.items() if v)}"
        )
    return cands
