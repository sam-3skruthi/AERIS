"""OllamaProvider / structured interpreter with a fake HTTP client: valid, malformed,
incomplete, failed and timed-out responses. No live model is used here."""

import json
from typing import Any

import httpx
import pytest

from missionstate.parsing import ParserError, StructuredOutputInterpreter
from missionstate.parsing.ollama import OllamaConfig, OllamaProvider, ProviderError, llm_prompt
from missionstate.schema.interpretation import InterpretationContext

VALID = {
    "intent": "instruct",
    "operation": "ADD",
    "items": [
        {"action": "survey", "target": {"text": "Zone A", "kind_hint": "zone", "declared": True}}
    ],
}


class FakeClient:
    def __init__(self, *responses: Any) -> None:
        self.responses = list(responses)
        self.bodies: list[dict[str, Any]] = []

    def post(self, url: str, json: dict[str, Any]) -> httpx.Response:
        self.bodies.append(json)
        r = self.responses.pop(0)
        if isinstance(r, Exception):
            raise r
        return r


def reply(content: str, status: int = 200) -> httpx.Response:
    req = httpx.Request("POST", "http://x/api/chat")
    return httpx.Response(status, json={"message": {"content": content}}, request=req)


def interp(client: FakeClient, attempts: int = 2) -> StructuredOutputInterpreter:
    prov = OllamaProvider(OllamaConfig(model="m", host="http://x"), client=client)
    return StructuredOutputInterpreter(prov, prompt_builder=llm_prompt, max_attempts=attempts)


def run(i: StructuredOutputInterpreter):  # type: ignore[no-untyped-def]
    return i.interpret("Survey Zone A.", 1, InterpretationContext.empty())


def test_valid_response_and_request_settings() -> None:
    c = FakeClient(reply(json.dumps(VALID)))
    turn = run(interp(c))
    assert turn.items[0].action == "survey"
    b = c.bodies[0]
    assert b["format"]["type"] == "object" and b["options"]["temperature"] == 0
    assert b["stream"] is False and b["think"] is False and b["model"] == "m"


def test_malformed_then_valid_retries_with_feedback() -> None:
    c = FakeClient(reply("not json"), reply(json.dumps(VALID)))
    run(interp(c))
    assert "rejected" in c.bodies[1]["messages"][1]["content"]


def test_incomplete_schema_is_rejected_after_bounded_retry() -> None:
    bad = json.dumps({"intent": "instruct", "operation": "ADD"})  # ADD without items
    c = FakeClient(reply(bad), reply(bad))
    with pytest.raises(ParserError):
        run(interp(c))
    assert len(c.bodies) == 2


def test_timeout_and_http_failures_are_provider_errors() -> None:
    with pytest.raises(ProviderError):
        run(interp(FakeClient(httpx.ReadTimeout("t"), httpx.ReadTimeout("t"))))
    with pytest.raises(ProviderError):
        run(interp(FakeClient(reply("x", 501), reply("x", 501))))
    with pytest.raises(ProviderError):
        run(interp(FakeClient(reply(""), reply(""))))


def test_provider_name_records_model() -> None:
    assert OllamaProvider(OllamaConfig(model="qwen3:4b")).name == "ollama:qwen3:4b"
