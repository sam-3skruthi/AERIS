"""Semantic interpretation: text -> ``TurnSemantic`` (raw, open vocabulary).

The ONLY package (with ``baselines/``) where model inference may happen. Every
interpreter is interchangeable behind ``SemanticInterpreter``; model-backed ones
sit behind ``StructuredProvider`` + ``StructuredOutputInterpreter`` (validation
+ retry-once). Nothing here grounds references, builds requests, or touches
``MissionState`` / ``SessionContext`` (DEC-030; boundary-tested).
"""

from missionstate.parsing.interpreter import (
    MalformedOutputError,
    ParserError,
    SchemaViolationError,
    SemanticInterpreter,
    UnparseableUtteranceError,
)
from missionstate.parsing.mock import DeterministicMockInterpreter, ScriptedProvider
from missionstate.parsing.rules import RuleBasedInterpreter
from missionstate.parsing.structured import (
    StructuredOutputInterpreter,
    StructuredPrompt,
    StructuredProvider,
    default_prompt,
    parse_turn_semantic,
)

__all__ = [
    "DeterministicMockInterpreter",
    "MalformedOutputError",
    "ParserError",
    "RuleBasedInterpreter",
    "SchemaViolationError",
    "ScriptedProvider",
    "SemanticInterpreter",
    "StructuredOutputInterpreter",
    "StructuredPrompt",
    "StructuredProvider",
    "UnparseableUtteranceError",
    "default_prompt",
    "parse_turn_semantic",
]
