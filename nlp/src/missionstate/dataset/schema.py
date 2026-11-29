"""Dataset schema ``mission-dialogue/v2`` (DEC-032, DEC-037; finalized DEC-043).

Four separated blocks:

* **SCENARIO** (``Scenario`` on the dialogue record) - id, family, initial state
  version, seed, policy, schedule position. Source of truth for *what* happens.
* **TURN** (``DatasetExample`` top level + ``Realization``) - utterance and
  realization metadata.
* **GOLD SEMANTICS** (``GoldSemantics``) - the independent gold: intent,
  operation(s), raw turn, canonical request, typed-value annotations, expected
  resolution / conflicts / transition / diff and state references.
* **ANNOTATION** (``Annotations``) - categories, difficulty, hard sets, step type.

Field provenance (see ``docs/DATASET.md`` §2):
  SOURCE-OF-TRUTH: ``Scenario.*``, ``GoldSemantics.step``, ``GoldSemantics.request``,
    ``GoldSemantics.turn_semantic``, ``GoldSemantics.intent``, ``Realization.*``.
  DERIVED (deterministically from the above by the engine/validator or by
    projection): ``GoldSemantics.operation(s)``, ``entities``, ``references``,
    ``priority``, ``temporal``, ``constraints``, ``relations``, ``resolution``,
    ``conflicts``, ``conflict_types``, ``transition``, ``clarification``,
    ``unsupported_concepts``, ``state_*_version``, ``diff``, ``Annotations.*``,
    ``DialogueRecord.states``.
  MODEL-PREDICTION fields: none are stored in the dataset; predictions live in
    ``experiments/`` outputs and are compared against the fields above.

States are stored once per dialogue and referenced by version.

Three separated layers per example:

* **scenario semantics** (``GoldSemantics``) - produced from the structured
  scenario and the real deterministic pipeline; never from language;
* **language realization** (``Realization``) - text + template id + seed;
* **evaluation annotations** (``Annotations``) - categories, difficulty,
  split, derived typed-value gold used by the metrics.

States are stored once per dialogue (``DialogueRecord.states``) and referenced
by ``(dialogue_id, state_version)``; a turn carries ``state_before_version``
and ``state_after_version`` plus the diff, never a duplicated full state.
"""

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from missionstate.schema.enums import (
    ConflictType,
    Intent,
    TransitionOutcome,
    UpdateOperation,
    ValidationOutcome,
)
from missionstate.schema.mission_state import MissionState
from missionstate.schema.transition import StateDiff
from missionstate.schema.turn import TurnSemantic
from missionstate.schema.update import Conflict, UpdateRequest

DATASET_SCHEMA_VERSION: Literal["mission-dialogue/v2"] = "mission-dialogue/v2"


class Category(StrEnum):
    """Stratification labels (spec/03 §4 + owner list). A turn may carry several."""

    SIMPLE_ADD = "simple_add"
    ENTITY_DECLARATION = "entity_declaration"
    MODIFY = "modify"
    REMOVE = "remove"
    OVERRIDE = "override"
    NO_OP = "no_op"
    CLARIFY = "clarify"
    CLARIFICATION_CONTINUATION = "clarification_continuation"
    COREFERENCE = "coreference"
    ALIAS = "alias"
    SPATIAL_REFERENCE = "spatial_reference"
    TEMPORAL_REFERENCE = "temporal_reference"
    PRIORITY_UPDATE = "priority_update"
    CONSTRAINT = "constraint"
    CONFLICTING_CONSTRAINT = "conflicting_constraint"
    DEPENDENCY = "dependency"
    RESOURCE = "resource"
    AMBIGUITY = "ambiguity"
    UNSUPPORTED = "unsupported"
    COMPOUND = "compound"
    LONG_DIALOGUE = "long_dialogue"
    OOD_LEXICAL = "ood_lexical"
    OOD_PATTERN = "ood_pattern"


class Difficulty(StrEnum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class Split(StrEnum):
    TRAIN = "train"
    DEV = "dev"
    TEST = "test"


class HardSet(StrEnum):
    """Owner's hard test subsets (STEP 6). A test turn may belong to several."""

    COREFERENCE_AMBIGUITY = "hard_coreference_ambiguity"
    LONG_CONTEXT = "hard_long_context"
    UNSEEN_LEXICAL = "hard_unseen_lexical"
    UNSEEN_PATTERN = "hard_unseen_pattern"
    COMPOUND = "hard_compound"
    CONTRADICTION = "hard_contradiction"
    TEMPORAL = "hard_temporal"
    PRIORITY = "hard_priority"
    UNSUPPORTED = "hard_unsupported"
    CLARIFICATION_CONTINUATION = "hard_clarification_continuation"


class RealizationForm(StrEnum):
    DIRECT = "direct"
    CONVERSATIONAL = "conversational"
    ELLIPTICAL = "elliptical"
    REFERENCE = "reference"
    COMPOUND = "compound"
    TEMPORAL = "temporal"
    CONFLICT = "conflict"
    OVERRIDE = "override"


class _Model(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class PolicyConfig(_Model):
    """Everything that influenced gold and must be replayed identically."""

    priority_policy: str = "top_only"
    resolver_version: str = "context/1"
    engine_version: str = "state/1"
    validator_version: str = "validation/1"
    interpreter_for_replay: str = "rules"


class Scenario(_Model):
    """SCENARIO block: the structured source of truth for one dialogue."""

    scenario_id: str
    scenario_family: str
    initial_state_version: int = Field(default=0, description="always 0: an empty mission")
    generation_seed: int
    seed_attempt: int = Field(
        default=0, description=">0 when re-seeded to avoid an exact duplicate"
    )
    policy: PolicyConfig
    schedule_index: int = Field(description="dialogue index in the generation schedule")
    schedule_round: int


class GoldEntity(_Model):
    """Typed-value entity annotation (DEC-008 Q4): what the turn *mentions*."""

    mention: str
    entity_id: str | None
    kind: str | None
    declared: bool = False


class GoldReference(_Model):
    expression: str
    kind: str  # task | entity | constraint
    resolved_id: str | None  # None when ambiguous/unresolved
    candidates: tuple[str, ...] = ()


class GoldSemantics(_Model):
    """Scenario-derived truth. ``turn_semantic`` is the *raw* gold an interpreter should
    produce (built from the structured step, not from the text); ``request`` is the
    canonical gold after grounding; ``transition`` fields are the engine's verdict."""

    gold_source: Literal["step"] = Field(
        default="step", description="gold comes from the structured step spec, never from context/"
    )
    step: str = Field(default="", description="human-readable structured intent (audit chain)")
    intent: Intent
    operation: UpdateOperation = Field(description="primary operation (DEC-042)")
    operations: tuple[UpdateOperation, ...] = Field(
        default=(),
        description="atomic operation kinds present in the request, canonical order (DEC-042)",
    )
    turn_semantic: TurnSemantic
    request: UpdateRequest
    entities: tuple[GoldEntity, ...] = ()
    references: tuple[GoldReference, ...] = ()
    priority: dict[str, int] = Field(default_factory=dict, description="task_id -> new rank")
    temporal: tuple[str, ...] = Field(default=(), description="raw temporal phrases grounded")
    constraints: tuple[str, ...] = Field(
        default=(), description="constraint kinds created/overridden"
    )
    relations: tuple[str, ...] = Field(default=(), description="relation keys / dependency pairs")
    resolution: ValidationOutcome
    conflicts: tuple[Conflict, ...] = ()
    conflict_types: tuple[ConflictType, ...] = ()
    transition: TransitionOutcome
    clarification: str | None = None
    unsupported_concepts: tuple[str, ...] = ()
    state_before_version: int
    state_after_version: int
    diff: StateDiff


class Realization(_Model):
    utterance: str
    template_id: str
    form: RealizationForm
    template_pool: str  # core | held_out
    lexicon_pool: str  # core | held_out
    realization_seed: int


class Annotations(_Model):
    categories: tuple[Category, ...]
    difficulty: Difficulty
    hard_sets: tuple[HardSet, ...] = ()
    step_type: str


class DatasetExample(_Model):
    """TURN block + gold + annotation. ``scenario_id``/``generation_seed``/``policy`` are
    copied from the dialogue's ``Scenario`` for flat, standalone use of a turn."""

    dataset_version: Literal["mission-dialogue/v2"] = DATASET_SCHEMA_VERSION
    example_id: str
    scenario_id: str
    dialogue_id: str
    turn_id: int
    split: Split
    generation_seed: int
    policy: PolicyConfig
    gold: GoldSemantics
    realization: Realization
    annotations: Annotations


class DialogueRecord(_Model):
    dataset_version: Literal["mission-dialogue/v2"] = DATASET_SCHEMA_VERSION
    dialogue_id: str
    split: Split
    scenario: Scenario
    states: tuple[MissionState, ...] = Field(description="every version, index == state_version")
    turns: tuple[DatasetExample, ...]

    # flat accessors (derived from ``scenario``)
    @property
    def scenario_id(self) -> str:
        return self.scenario.scenario_id

    @property
    def scenario_family(self) -> str:
        return self.scenario.scenario_family

    @property
    def generation_seed(self) -> int:
        return self.scenario.generation_seed

    @property
    def policy(self) -> PolicyConfig:
        return self.scenario.policy

    def state(self, version: int) -> MissionState:
        return self.states[version]


class DatasetManifest(_Model):
    dataset_version: Literal["mission-dialogue/v2"] = DATASET_SCHEMA_VERSION
    generator_version: str
    master_seed: int
    policy: PolicyConfig
    schedule: tuple[str, ...] = Field(default=(), description="family schedule used (per round)")
    dialogues: int
    turns: int
    split_counts: dict[str, int]
    category_counts: dict[str, int]
    hard_set_counts: dict[str, int]
    template_counts: dict[str, int]
    template_registry_hash: str
    lexicon_hash: str
    generated_at: str
    notes: tuple[str, ...] = ()
