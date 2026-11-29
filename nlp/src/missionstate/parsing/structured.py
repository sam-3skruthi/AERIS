"""Generic structured-output boundary for model-backed interpreters (DEC-030).

A **provider** is anything that turns a ``StructuredPrompt`` into raw text -
a local runtime, a hosted API, or a test double. It knows nothing about
``TurnSemantic``. The **adapter** owns the contract: it builds the prompt with
the JSON Schema, parses the reply, validates it, and retries **once** with
the validation error fed back. Malformed output never leaves this module
except as ``ParserError``.

No provider is implemented here (DEC-008 Q8): ``LocalModelProvider`` /
``HostedModelProvider`` are future adapters of the same protocol.
"""

import json
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Protocol

from pydantic import ValidationError

from missionstate.parsing.interpreter import (
    MalformedOutputError,
    ParserError,
    SchemaViolationError,
)
from missionstate.schema.interpretation import InterpretationContext
from missionstate.schema.turn import TurnSemantic

_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.MULTILINE)


@dataclass(frozen=True)
class StructuredPrompt:
    """Provider-agnostic request: instructions + the JSON Schema the reply must satisfy."""

    system: str
    user: str
    json_schema: dict[str, Any]
    repair_feedback: str | None = None  # set on the retry attempt


class StructuredProvider(Protocol):
    """Turns a prompt into raw text. One per runtime; replaceable without touching anything else."""

    name: str

    def complete(self, prompt: StructuredPrompt) -> str: ...


PromptBuilder = Callable[[str, int, InterpretationContext], tuple[str, str]]


def default_prompt(text: str, turn_id: int, context: InterpretationContext) -> tuple[str, str]:
    """System/user prompt pair (spec/07 A). Vocabulary-open: raw fields are free text."""
    system = (
        "You are the semantic parser for a UAV mission-state system. Interpret the operator's "
        "current utterance and output ONLY a JSON object matching the supplied schema. Rules: "
        "never invent targets, times, priorities or constraints; use the raw words the operator "
        "used; mark a mention 'declared' only when the utterance explicitly introduces a new "
        "named place; set needs_clarification when the request is not interpretable; "
        "preserve negation and precedence language; do not execute or validate the mission."
    )
    known = ", ".join(
        f"{e.name} ({e.kind})" + (f" aka {', '.join(e.aliases)}" if e.aliases else "")
        for e in context.known_entities
    )
    recent = "\n".join(f"- {u}" for u in context.recent_utterances[-5:])
    user = (
        f"turn_id: {turn_id}\n"
        f"known places: {known or 'none'}\n"
        f"recent turns:\n{recent or '- none'}\n"
        f"pending question: {context.pending_question or 'none'}\n"
        f"utterance: {text}"
    )
    return system, user


@dataclass
class StructuredOutputInterpreter:
    """``SemanticInterpreter`` over any ``StructuredProvider`` with validation + retry-once."""

    provider: StructuredProvider
    prompt_builder: PromptBuilder = default_prompt
    max_attempts: int = 2
    name: str = field(init=False)
    last_attempts: int = field(default=0, init=False)
    last_raw: str | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        self.name = f"structured[{self.provider.name}]"

    def interpret(self, text: str, turn_id: int, context: InterpretationContext) -> TurnSemantic:
        system, user = self.prompt_builder(text, turn_id, context)
        schema = TurnSemantic.model_json_schema()
        feedback: str | None = None
        last_raw: str | None = None
        last_error: ParserError | None = None
        self.last_attempts, self.last_raw = 0, None
        for _attempt in range(self.max_attempts):
            self.last_attempts += 1
            try:
                raw = self.provider.complete(
                    StructuredPrompt(
                        system=system, user=user, json_schema=schema, repair_feedback=feedback
                    )
                )
            except ParserError as err:  # transport failure: do not retry (timeouts would multiply)
                last_error = err
                break
            last_raw = raw
            self.last_raw = raw
            try:
                return parse_turn_semantic(raw, turn_id=turn_id, text=text)
            except ParserError as err:
                last_error = err
                feedback = (
                    f"Your previous output was rejected: {err}. "
                    "Return only valid JSON for the schema."
                )
        assert last_error is not None
        raise type(last_error)(str(last_error), raw_output=last_raw, attempts=self.last_attempts)


def parse_turn_semantic(raw: str, *, turn_id: int, text: str) -> TurnSemantic:
    """Strict structured-output validation: JSON -> ``TurnSemantic`` or ``ParserError``.

    ``turn_id`` and ``text`` are authoritative from the caller; a backend may omit
    them, but if it supplies different values the output is rejected.
    """
    cleaned = _FENCE.sub("", raw.strip())
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as err:
        raise MalformedOutputError(f"output is not valid JSON: {err.msg}", raw_output=raw) from err
    if not isinstance(data, dict):
        raise MalformedOutputError("output is not a JSON object", raw_output=raw)
    for key, expected in (("turn_id", turn_id), ("text", text)):
        if key in data and data[key] != expected:
            raise SchemaViolationError(f"{key} does not match the request", raw_output=raw)
    data.setdefault("turn_id", turn_id)
    data.setdefault("text", text)
    try:
        return TurnSemantic.model_validate(data)
    except ValidationError as err:
        problems = "; ".join(
            f"{'.'.join(str(p) for p in e['loc']) or '<root>'}: {e['msg']}" for e in err.errors()
        )
        raise SchemaViolationError(f"schema violation: {problems}", raw_output=raw) from err
