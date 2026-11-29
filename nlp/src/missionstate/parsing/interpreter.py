"""The ``SemanticInterpreter`` interface and its error contract.

``interpret(text, turn_id, context) -> TurnSemantic`` is the only thing the
rest of the pipeline knows about a parser. Implementations are interchangeable
(deterministic mock, rule grammar, local LLM, hosted LLM) and must:

* produce a validated ``TurnSemantic`` (raw, open vocabulary) - nothing else;
* never construct or mutate ``MissionState`` or ``SessionContext``;
* never call the engine, the validator, or reference grounding;
* raise ``ParserError`` (never return garbage) when no valid output can be
  produced - the caller decides how to fail safely.
"""

from typing import Protocol

from missionstate.schema.interpretation import InterpretationContext
from missionstate.schema.turn import TurnSemantic


class ParserError(Exception):
    """A semantic interpretation could not be produced. Carries the raw output, if any."""

    def __init__(self, message: str, *, raw_output: str | None = None, attempts: int = 1) -> None:
        super().__init__(message)
        self.raw_output = raw_output
        self.attempts = attempts


class MalformedOutputError(ParserError):
    """The backend's output was not parseable as the requested structure (e.g. bad JSON)."""


class SchemaViolationError(ParserError):
    """The output parsed but violates ``TurnSemantic`` (missing fields, bad enum, range...)."""


class UnparseableUtteranceError(ParserError):
    """A deterministic interpreter has no rule/script for this utterance."""


class SemanticInterpreter(Protocol):
    @property
    def name(self) -> str: ...

    def interpret(self, text: str, turn_id: int, context: InterpretationContext) -> TurnSemantic:
        """Raw semantic interpretation of one utterance, or ``ParserError``."""
        ...
