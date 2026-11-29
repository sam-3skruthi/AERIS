"""B1 - whole-state prediction baseline (research baseline only; never in the app path).

Instead of emitting a typed ``UpdateRequest`` that a deterministic engine applies, this baseline
asks the model to emit the **complete next mission state** as JSON. It therefore bypasses reference
resolution, validation, conflict detection and the transactional engine by construction - that is
exactly the design being compared against.

To keep the architecture boundary honest this module never constructs a ``MissionState``: it returns
the raw parsed JSON object. The *evaluation harness* (``missionstate.evaluation``) is the component
that tries to validate that object against the contract, which is also how the "invalid state rate"
metric is measured. Nothing in ``orchestration``/``api`` imports this module.
"""

import json
import re
from dataclasses import dataclass, field
from typing import Any

from missionstate.parsing.interpreter import MalformedOutputError, ParserError
from missionstate.parsing.structured import StructuredPrompt, StructuredProvider

_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.MULTILINE)

SYSTEM = (
    "You maintain the mission state of a UAV mission. You are given the CURRENT mission state as "
    "JSON and the operator's latest instruction. Output ONLY the COMPLETE updated mission state as "
    "a single JSON object matching the supplied schema - not a diff, not a description. Rules: "
    "copy every object that does not change exactly as it is; keep ids stable; increment "
    "state_version by exactly 1 if anything changed, otherwise keep it; invent nothing the "
    "operator did not ask for; if the instruction cannot or must not be applied, return the "
    "current state unchanged."
)


@dataclass
class WholeStateBaseline:
    """``predict`` returns the raw JSON object the model produced (never a typed state)."""

    provider: StructuredProvider
    schema: dict[str, Any]
    max_attempts: int = 2
    name: str = field(init=False)
    last_attempts: int = field(default=0, init=False)
    last_raw: str | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        self.name = f"b1-whole-state[{self.provider.name}]"

    def prompt(self, state_json: str, utterance: str, recent: tuple[str, ...]) -> StructuredPrompt:
        history = "\n".join(f"- {u}" for u in recent[-5:]) or "- none"
        user = (
            f"CURRENT MISSION STATE:\n{state_json}\n\n"
            f"RECENT OPERATOR TURNS:\n{history}\n\n"
            f"LATEST INSTRUCTION: {utterance}\n\n"
            "Output the complete updated mission state as JSON."
        )
        return StructuredPrompt(system=SYSTEM, user=user, json_schema=self.schema)

    def predict(
        self, state_json: str, utterance: str, recent: tuple[str, ...] = ()
    ) -> dict[str, Any]:
        prompt = self.prompt(state_json, utterance, recent)
        self.last_attempts, self.last_raw = 0, None
        last_error: ParserError | None = None
        for _attempt in range(self.max_attempts):
            self.last_attempts += 1
            try:
                raw = self.provider.complete(prompt)
            except ParserError as err:  # transport failure: contained, not retried
                last_error = err
                break
            self.last_raw = raw
            try:
                data = json.loads(_FENCE.sub("", raw.strip()))
            except json.JSONDecodeError as err:
                last_error = MalformedOutputError(f"not valid JSON: {err.msg}", raw_output=raw)
                continue
            if not isinstance(data, dict):
                last_error = MalformedOutputError("output is not a JSON object", raw_output=raw)
                continue
            return data
        assert last_error is not None
        raise last_error
