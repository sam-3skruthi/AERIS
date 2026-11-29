# Parsing — semantic interpretation interface (Task 4)

Code: `src/missionstate/parsing/` — `interpreter.py` (interface + errors),
`structured.py` (provider protocol + structured-output adapter), `mock.py`
(deterministic test doubles), `rules.py` (rule-based surface grammar).
Input context type: `schema/interpretation.py`.

## 1. Interface

```
SemanticInterpreter.interpret(text, turn_id, context: InterpretationContext) -> TurnSemantic
                                                                    raises ParserError
```

- `InterpretationContext` is **plain surface data** built by `context/`
  (`SessionContext.interpretation_context()`): known entity names/kinds/aliases,
  the last five utterances, the pending question. **No ids, no state.**
- Output is the raw, open-vocabulary `TurnSemantic` only. An interpreter never
  constructs/mutates `MissionState` or `SessionContext`, never calls the
  engine/validator, never grounds references (boundary-tested: `parsing/` may
  import only `schema/` and itself; `context/` never imports `parsing/`).
- Failure contract: `ParserError` (`MalformedOutputError`, `SchemaViolationError`,
  `UnparseableUtteranceError`) carrying `raw_output` and `attempts`. The caller
  leaves session and state untouched (tested).

Turn protocol (all deterministic components):

```
turn       = interpreter.interpret(text, n, session.interpretation_context())
resolution = ContextResolver().resolve(turn, session)
result     = state.apply(session.state, resolution.request, validator)
session    = resolution.session.observe(result, resolution.referenced, utterance=text)
```

## 2. Implementations

| Class | Purpose | Status |
|---|---|---|
| `DeterministicMockInterpreter(script)` | exact utterance → scripted `TurnSemantic`; anything else raises | pipeline verification only |
| `RuleBasedInterpreter` | documented surface grammar (§3) | pipeline verification + candidate **B0** baseline |
| `StructuredOutputInterpreter(provider)` | any `StructuredProvider` + validation + retry-once | the path for local/hosted LLMs |
| `ScriptedProvider(outputs)` | canned raw outputs, records prompts | tests only |

No concrete LLM provider exists (DEC-008 Q8, DEC-030). A local or hosted
provider is a class with `name` and `complete(StructuredPrompt) -> str`; it
sees the system/user prompt, the JSON Schema and optional repair feedback, and
returns text. Adding one touches nothing outside `parsing/`.

## 3. Rule grammar (surface segmentation only)

The grammar in `rules.py`'s module docstring is the specification. Key
properties:

- It **segments and labels**; it does not normalise vocabulary (that stays in
  `context/vocabulary.py`). Its lexicon (verbs, kind words, role/priority/
  temporal patterns) exists to find phrase boundaries.
- Declaration rule (DEC-027): `declared=True` only for `DECLARE` ("add a new
  waypoint called Alpha") and for **bare proper names** (kind keyword +
  designator, no article: "Zone A", "Route Red") not already known. Definite
  descriptions ("the north tower") are always references.
- Clauses split on `;`, `, then`, `and then`, and `and` only when the right
  side starts with a verb.
- `ANSWER`: a bare reference/noun phrase is accepted **only** while a question
  is pending, labelled `answer_clarification`.
- Confidence 1.0 for a grammar match; 0.6 for the fallback (unknown verb +
  recognisable place phrase, e.g. "deploy the ground robots to" + "Zone A").
- Anything else → `UnparseableUtteranceError`.

It is deliberately **not** tuned to gold labels; it is a documented grammar
whose failures are as informative as its successes for the B0 comparison.

## 4. Structured-output validation (`parse_turn_semantic`)

1. Strip code fences; `json.loads` → `MalformedOutputError` on failure or non-object.
2. `turn_id` / `text` are authoritative from the caller: absent → filled in;
   present but different → `SchemaViolationError`.
3. `TurnSemantic.model_validate` (closed schema, enums, confidence ∈ [0, 1],
   item/operation consistency, non-empty items) → `SchemaViolationError`
   with every problem listed.

Unknown *raw vocabulary* is **valid** at this boundary (DEC-011): the parser's
job is faithful interpretation; `UNSUPPORTED_REQUEST` is decided by `context/`.

## 5. Retry behaviour

`StructuredOutputInterpreter.max_attempts = 2` (PRD: retry once). On a
`ParserError` the adapter re-issues the same prompt with
`repair_feedback = "Your previous output was rejected: <error> ..."`. A second
failure raises the last error with `attempts=2` and the raw output. No
provider-specific logic; no partial output ever reaches `context/`.

## 6. Tests

`tests/unit/test_parsing_structured.py` (valid output, fences, 5 malformed
forms, 11 schema violations incl. missing fields / unknown enums / confidence
range / extra fields / turn mismatch, open raw vocabulary, multi-item +
negation + temporal + references, retry recovers, two failures fail safely,
no retry on success, prompt carries context not state, interchangeable
interpreters, mock determinism). `tests/unit/test_parsing_rules.py` (grammar).
`tests/unit/test_parsing_boundaries.py` (imports and code-level symbol checks).
`tests/integration/test_text_pipeline.py` (text → state for the required
utterances; unsupported flow; parser-error containment; clarification
continuation from text; **provider replacement yields identical states**;
determinism).

## 7. Limitations

- The rule grammar covers the documented forms only; word order variants,
  conjunction inside noun phrases, multi-sentence turns beyond the split
  rules, and any non-English input are unparseable.
- The grammar decides `declared` from surface form (bare proper name); a
  learned interpreter must make that decision from meaning. Both are
  explicit, never silent creation.
- No provider adapter is implemented; latency/structured-output support of
  concrete runtimes is unmeasured.
- Retry feedback is generic text; no schema-guided decoding is assumed.
