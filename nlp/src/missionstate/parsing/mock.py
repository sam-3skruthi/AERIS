"""Deterministic test doubles for pipeline verification (never evaluation systems).

* ``DeterministicMockInterpreter`` - a scripted ``SemanticInterpreter``: exact
  utterance -> ``TurnSemantic``. Anything unscripted is ``UnparseableUtteranceError``.
* ``ScriptedProvider`` - a ``StructuredProvider`` that replays canned raw
  outputs in order, for exercising the structured-output adapter (malformed
  output, retry, provider replacement) without any model.
"""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field

from missionstate.parsing.interpreter import UnparseableUtteranceError
from missionstate.parsing.structured import StructuredPrompt
from missionstate.schema.interpretation import InterpretationContext
from missionstate.schema.turn import TurnSemantic


def _key(text: str) -> str:
    return " ".join(text.lower().split()).strip(" .!?")


@dataclass
class DeterministicMockInterpreter:
    """Returns the scripted interpretation for an utterance, re-stamped with the turn id."""

    script: Mapping[str, TurnSemantic]
    name: str = "mock"

    def __post_init__(self) -> None:
        self.script = {_key(k): v for k, v in self.script.items()}

    def interpret(self, text: str, turn_id: int, context: InterpretationContext) -> TurnSemantic:
        scripted = self.script.get(_key(text))
        if scripted is None:
            raise UnparseableUtteranceError(f"no scripted interpretation for {text!r}")
        return TurnSemantic(**{**scripted.model_dump(), "turn_id": turn_id, "text": text})


@dataclass
class ScriptedProvider:
    """Replays raw outputs in order; records every prompt it received."""

    outputs: Iterable[str]
    name: str = "scripted"
    prompts: list[StructuredPrompt] = field(default_factory=list)

    def __post_init__(self) -> None:
        self._queue = list(self.outputs)

    def complete(self, prompt: StructuredPrompt) -> str:
        self.prompts.append(prompt)
        if not self._queue:
            raise RuntimeError("ScriptedProvider has no more outputs")
        return self._queue.pop(0)
