"""Dataset design and generation (mission-dialogue/v1).

Structured scenario -> gold via the real pipeline -> template realization ->
replay validation. The language layer is never the source of truth (DEC-032).
"""

from missionstate.dataset.audit import audit_markdown
from missionstate.dataset.generator import (
    FAMILIES,
    GENERATOR_VERSION,
    generate,
    generate_dialogue,
    manifest,
    split_for,
)
from missionstate.dataset.io import read_dialogues, write_dialogues, write_manifest
from missionstate.dataset.scaling import HARD_SET_MINIMUMS, SCALING_ROUNDS, SCALING_WEIGHTS, plan
from missionstate.dataset.schema import (
    DATASET_SCHEMA_VERSION,
    Category,
    DatasetExample,
    DatasetManifest,
    DialogueRecord,
    Difficulty,
    HardSet,
    PolicyConfig,
    Split,
)
from missionstate.dataset.validate import ValidationReport, report_markdown, validate

__all__ = [
    "DATASET_SCHEMA_VERSION",
    "FAMILIES",
    "GENERATOR_VERSION",
    "HARD_SET_MINIMUMS",
    "SCALING_ROUNDS",
    "SCALING_WEIGHTS",
    "Category",
    "DatasetExample",
    "DatasetManifest",
    "DialogueRecord",
    "Difficulty",
    "HardSet",
    "PolicyConfig",
    "Split",
    "ValidationReport",
    "audit_markdown",
    "generate",
    "generate_dialogue",
    "manifest",
    "plan",
    "read_dialogues",
    "report_markdown",
    "split_for",
    "validate",
    "write_dialogues",
    "write_manifest",
]
