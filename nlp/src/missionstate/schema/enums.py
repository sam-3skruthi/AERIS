"""Closed vocabularies of the NLP pipeline and the ``mission-state/v1`` contract.

Two families live here and must not be confused (docs/DECISIONS.md DEC-010):

* **Pipeline outcome vocabularies** - ``UpdateOperation`` (what the instruction
  requests), ``ValidationOutcome`` (validity/resolution verdict),
  ``TransitionOutcome`` (what happened to the state) and ``ConflictType``
  (why something is invalid). These are NLP-internal and never appear inside
  ``MissionState``.
* **Contract lifecycle vocabularies** - ``TaskStatus``, ``TaskRole``,
  ``ConstraintStatus``. These appear inside ``MissionState``.

The canonical mission ontology (actions, constraint kinds, spatial kinds, ...)
lives in ``missionstate.schema.ontology``.
"""

from enum import StrEnum


class UpdateOperation(StrEnum):
    """What the operator's instruction *requests*, as produced by interpretation.

    Whether it is applied is decided later by the validator and the engine
    (``ValidationOutcome`` + ``TransitionOutcome``). ``OVERRIDE`` is valid only
    when the instruction explicitly supersedes an existing, resolved
    instruction or constraint (DEC-008 Q3); it is never a synonym for
    ``MODIFY``. ``CLARIFY`` is reserved for turns whose operation itself cannot
    be determined from the language.
    """

    ADD = "ADD"
    MODIFY = "MODIFY"
    REMOVE = "REMOVE"
    OVERRIDE = "OVERRIDE"
    CLARIFY = "CLARIFY"
    NO_OP = "NO_OP"


class Intent(StrEnum):
    """Communicative act of a turn (DEC-008 Q1), orthogonal to ``UpdateOperation``.

    PROVISIONAL member list; may be refined (additively) by the dataset task.
    """

    INSTRUCT = "instruct"
    REVISE = "revise"
    CANCEL = "cancel"
    ACKNOWLEDGE = "acknowledge"
    QUERY = "query"
    ANSWER_CLARIFICATION = "answer_clarification"
    OTHER = "other"


class ValidationOutcome(StrEnum):
    """Validity / resolution verdict for a requested update (DEC-010).

    Produced by ``context/`` (resolution, normalization) and ``validation/``.
    Separate from ``ConflictType``: a conflict explains *why* a request is
    ``INVALID_REQUEST``; the outcome says *what kind* of verdict was reached.
    """

    VALID = "VALID"
    NEEDS_CLARIFICATION = "NEEDS_CLARIFICATION"
    UNSUPPORTED_REQUEST = "UNSUPPORTED_REQUEST"
    INVALID_REQUEST = "INVALID_REQUEST"


class TransitionOutcome(StrEnum):
    """What the deterministic engine decided happened to the mission state.

    Mapping (DEC-010): ``VALID`` + state-changing request -> ``COMMITTED``
    (``state_version`` + 1); ``VALID`` + ``NO_OP`` -> ``NO_CHANGE``; any other
    ``ValidationOutcome`` -> ``NOT_APPLIED``. In the last two cases the state is
    byte-identical to the previous version.
    """

    COMMITTED = "COMMITTED"
    NO_CHANGE = "NO_CHANGE"
    NOT_APPLIED = "NOT_APPLIED"


class ConflictType(StrEnum):
    """Why a request is invalid against the current state (owner taxonomy, DEC-010).

    A conflict is always *between* the request and existing mission content.
    Unsupported or unresolvable requests are ``ValidationOutcome`` values, not
    conflicts.
    """

    TASK_CONFLICT = "task_conflict"
    CONSTRAINT_CONFLICT = "constraint_conflict"
    PRIORITY_CONFLICT = "priority_conflict"
    TEMPORAL_CONFLICT = "temporal_conflict"
    SPATIAL_CONFLICT = "spatial_conflict"
    DEPENDENCY_CONFLICT = "dependency_conflict"
    RESOURCE_CONFLICT = "resource_conflict"
    REFERENCE_CONFLICT = "reference_conflict"


class TaskStatus(StrEnum):
    """Lifecycle of a task. ``REMOVE`` sets ``cancelled``; cancelled tasks persist for audit."""

    ACTIVE = "active"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class TaskRole(StrEnum):
    """Primary vs. backup/fallback role, orthogonal to status (DEC-009 R6)."""

    PRIMARY = "primary"
    BACKUP = "backup"


class ConstraintStatus(StrEnum):
    """Lifecycle of a constraint (DEC-009 R2). ``overridden`` = explicit OVERRIDE applied."""

    ACTIVE = "active"
    OVERRIDDEN = "overridden"
    CANCELLED = "cancelled"
