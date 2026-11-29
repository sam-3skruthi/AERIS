"""``OllamaProvider`` - a real local-LLM ``StructuredProvider`` (Ollama ``/api/chat``).

Implements only ``complete(StructuredPrompt) -> str``. Schema validation, the bounded
retry-with-feedback loop and ``ParserError`` containment live in
``StructuredOutputInterpreter``; this class turns transport failures into
``ProviderError`` (a ``ParserError``) so a dead/slow runtime can never reach the state.

Configuration is explicit and environment-driven (no secrets involved):

* ``OLLAMA_HOST``                (default ``http://localhost:11434``)
* ``MISSIONSTATE_OLLAMA_MODEL``  (default ``qwen3:4b``)

Decoding is schema-constrained (``format`` = the ``TurnSemantic`` JSON Schema),
``temperature=0`` and a fixed seed for reproducibility. Nothing here pretends to be
a model: if the runtime is unreachable the call fails with ``ProviderError``.
"""

import os
from dataclasses import dataclass, field
from typing import Any

from missionstate.parsing.interpreter import ParserError
from missionstate.parsing.structured import StructuredOutputInterpreter, StructuredPrompt
from missionstate.schema.interpretation import InterpretationContext

DEFAULT_HOST = "http://localhost:11434"
DEFAULT_MODEL = "qwen3:4b"


class ProviderError(ParserError):
    """The model runtime failed (unreachable, timeout, HTTP error, empty reply)."""


@dataclass
class OllamaConfig:
    model: str = field(
        default_factory=lambda: os.environ.get("MISSIONSTATE_OLLAMA_MODEL", DEFAULT_MODEL)
    )
    host: str = field(default_factory=lambda: os.environ.get("OLLAMA_HOST", DEFAULT_HOST))
    timeout_s: float = 120.0
    temperature: float = 0.0
    seed: int = 20260922
    num_predict: int = 700


@dataclass
class OllamaProvider:
    config: OllamaConfig = field(default_factory=OllamaConfig)
    name: str = field(init=False)
    client: Any = None  # injectable httpx-compatible client (tests)
    extra_options: dict[str, Any] = field(default_factory=dict)  # e.g. {"num_ctx": 8192}

    def __post_init__(self) -> None:
        self.name = f"ollama:{self.config.model}"

    def complete(self, prompt: StructuredPrompt) -> str:
        import httpx  # optional extra: `llm`

        user = prompt.user
        if prompt.repair_feedback:
            user = f"{user}\n\n{prompt.repair_feedback}"
        body = {
            "model": self.config.model,
            "stream": False,
            "think": False,
            "format": prompt.json_schema,
            "messages": [
                {"role": "system", "content": prompt.system},
                {"role": "user", "content": user},
            ],
            "options": {
                "temperature": self.config.temperature,
                "seed": self.config.seed,
                "num_predict": self.config.num_predict,
                **self.extra_options,
            },
        }
        client = self.client or httpx.Client(timeout=self.config.timeout_s)
        try:
            resp = client.post(f"{self.config.host.rstrip('/')}/api/chat", json=body)
            resp.raise_for_status()
            data = resp.json()
        except httpx.TimeoutException as err:
            raise ProviderError(f"Ollama request timed out after {self.config.timeout_s}s") from err
        except httpx.HTTPError as err:
            raise ProviderError(f"Ollama request failed: {type(err).__name__}: {err}") from err
        except ValueError as err:
            raise ProviderError("Ollama returned a non-JSON HTTP body") from err
        content = (data.get("message") or {}).get("content") if isinstance(data, dict) else None
        if not isinstance(content, str) or not content.strip():
            raise ProviderError("Ollama returned an empty message", raw_output=str(data)[:500])
        return content


FEW_SHOT = """\
Output format: ONE JSON object. Keys: intent (instruct|revise|cancel|acknowledge|query|\
answer_clarification|other), operation (ADD|MODIFY|REMOVE|OVERRIDE|CLARIFY|NO_OP), items (list), \
confidence (0-1). Each item may have: action, target {text, kind_hint, declared}, reference, \
role, priority, constraint, temporal, relation, related {text}, resource, negated, precedence, \
extra.
Use the operator's raw words. "that/it/that one/the survey" go in `reference`, never in `target`.
A place is `declared`: true only if the operator introduces a NEW named place ("add a new zone \
called X"); a first plain mention like "Survey Zone A" is also declared when it is a bare \
proper name ("Zone A").
Examples:
"Survey Zone A." -> {"intent":"instruct","operation":"ADD","items":[{"action":"survey","target":\
{"text":"Zone A","kind_hint":"zone","declared":true}}]}
"Make that the highest priority." -> {"intent":"revise","operation":"MODIFY","items":[{"action":\
"make","reference":"that","priority":"highest priority"}]}
"Move that one to Zone B." -> {"intent":"revise","operation":"MODIFY","items":[{"action":"move",\
"reference":"that one","target":{"text":"Zone B","kind_hint":"zone"}}]}
"Cancel the survey." -> {"intent":"cancel","operation":"REMOVE","items":[{"action":"cancel",\
"reference":"the survey"}]}
"Do not enter Zone Red." -> {"intent":"instruct","operation":"ADD","items":[{"constraint":\
"do not enter","negated":true,"target":{"text":"Zone Red","kind_hint":"zone","declared":true}}]}
"Override that restriction." -> {"intent":"revise","operation":"OVERRIDE","items":[{"action":\
"override","reference":"that restriction","precedence":"override"}]}
"Patrol Zone B after the survey." -> {"intent":"instruct","operation":"ADD","items":[{"action":\
"patrol","target":{"text":"Zone B","kind_hint":"zone","declared":true},"relation":"after",\
"related":{"text":"the survey"}}]}
"Assign UAV-1 to survey Zone A." -> {"intent":"instruct","operation":"ADD","items":[{"action":\
"survey","target":{"text":"Zone A","kind_hint":"zone","declared":true},"resource":"UAV-1",\
"extra":{"kind":"uav"}}]}
"Okay, keep the plan." -> {"intent":"acknowledge","operation":"NO_OP","items":[]}
Hard rules: the DESTINATION of "move X to Y" goes in `target` (Y) and the thing moved in \
`reference` or `target`; NEVER use `relation`/`related` for "to". `relation` is only for \
after/before (task ordering) or compass relations between places. A "do not enter/avoid/stay \
out of Z" restriction MUST carry Z as `target`. Leave `extra` empty unless needed.
If the operator's request cannot be interpreted, output {"intent":"other","operation":"CLARIFY",\
"items":[],"needs_clarification":true,"clarification_reason":"<why>"}.
"""

FEW_SHOT_V2 = """\
Output format: ONE JSON object. Keys: intent (instruct|revise|cancel|acknowledge|query|\
answer_clarification|other), operation (ADD|MODIFY|REMOVE|OVERRIDE|CLARIFY|NO_OP), items (list), \
confidence (0-1). Each item may have: action, target {text, kind_hint, declared}, reference, \
role, priority, constraint, temporal, relation, related {text}, resource, negated, precedence, \
extra.
Use the operator's raw words. "that/it/that one/the survey" go in `reference`, never in `target`.
A place is `declared`: true only if the operator introduces a NEW named place ("add a new zone \
called X"); a first plain mention like "Survey Zone A" is also declared when it is a bare \
proper name ("Zone A").
Examples:
"Scan Sector Kilo." -> {"intent":"instruct","operation":"ADD","items":[{"action":"scan","target":\
{"text":"Sector Kilo","kind_hint":"zone","declared":true}}]}
"Raise that to top priority." -> {"intent":"revise","operation":"MODIFY","items":[{"action":\
"raise","reference":"that","priority":"top priority"}]}
"Shift that one to Route Gold." -> {"intent":"revise","operation":"MODIFY","items":[{"action":\
"shift","reference":"that one","target":{"text":"Route Gold","kind_hint":"route"}}]}
"Drop the inspection." -> {"intent":"cancel","operation":"REMOVE","items":[{"action":"drop",\
"reference":"the inspection"}]}
"Never enter Zone Amber." -> {"intent":"instruct","operation":"ADD","items":[{"constraint":\
"never enter","negated":true,"target":{"text":"Zone Amber","kind_hint":"zone","declared":true}}]}
"Waive that restriction." -> {"intent":"revise","operation":"OVERRIDE","items":[{"action":\
"waive","reference":"that restriction","precedence":"waive"}]}
"Monitor Tower Echo after the sweep." -> {"intent":"instruct","operation":"ADD","items":[{"action":\
"monitor","target":{"text":"Tower Echo","kind_hint":"structure","declared":true},\
"relation":"after","related":{"text":"the sweep"}}]}
"Put UAV-7 on the sweep." -> {"intent":"instruct","operation":"ADD","items":[{"reference":\
"the sweep","resource":"UAV-7","extra":{"kind":"uav"}}]}
"Thanks, that is fine." -> {"intent":"acknowledge","operation":"NO_OP","items":[]}
Hard rules: the DESTINATION of "move X to Y" goes in `target` (Y) and the thing moved in \
`reference` or `target`; NEVER use `relation`/`related` for "to". `relation` is only for \
after/before (task ordering) or compass relations between places. A "do not enter/avoid/stay \
out of Z" restriction MUST carry Z as `target`. Leave `extra` empty unless needed.
If the operator's request cannot be interpreted, output {"intent":"other","operation":"CLARIFY",\
"items":[],"needs_clarification":true,"clarification_reason":"<why>"}.
"""


def llm_prompt(text: str, turn_id: int, context: InterpretationContext) -> tuple[str, str]:
    """Prompt **v1** (historical; used by the 2026-11-23 evaluation runs). Two of its examples
    occur verbatim in the test split - see ``scripts/audit_prompt_leakage.py``."""
    from missionstate.parsing.structured import default_prompt

    system, user = default_prompt(text, turn_id, context)
    return f"{system}\n\n{FEW_SHOT}", user


def llm_prompt_v2(text: str, turn_id: int, context: InterpretationContext) -> tuple[str, str]:
    """Prompt **v2**: same contract, examples written to be absent from every dataset split."""
    from missionstate.parsing.structured import default_prompt

    system, user = default_prompt(text, turn_id, context)
    return f"{system}\n\n{FEW_SHOT_V2}", user


PROMPTS = {"v1": llm_prompt, "v2": llm_prompt_v2}


def prompt_fingerprint(version: str) -> str:
    """sha256 of the fixed prompt text (system+examples) with an empty context."""
    import hashlib

    from missionstate.schema.interpretation import InterpretationContext as _Ctx

    system, _ = PROMPTS[version]("x", 1, _Ctx.empty())
    return hashlib.sha256(system.encode()).hexdigest()


def ollama_interpreter(
    config: OllamaConfig | None = None, *, max_attempts: int = 2, prompt: str = "v2"
) -> StructuredOutputInterpreter:
    """The proposed system's LLM interpreter: Ollama + schema validation + bounded retry."""
    return StructuredOutputInterpreter(
        provider=OllamaProvider(config or OllamaConfig()),
        prompt_builder=PROMPTS[prompt],
        max_attempts=max_attempts,
    )


def ollama_available(config: OllamaConfig | None = None, timeout_s: float = 2.0) -> bool:
    """True iff the Ollama server answers and the configured model is installed."""
    import httpx

    cfg = config or OllamaConfig()
    try:
        tags = httpx.get(f"{cfg.host.rstrip('/')}/api/tags", timeout=timeout_s).json()
    except (httpx.HTTPError, ValueError):
        return False
    return any(m.get("name") == cfg.model for m in tags.get("models", []))
