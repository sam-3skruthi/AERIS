# ADR-0002 — Producing module owns the contract

- **Status:** Accepted
- **Date:** 2026-09-20

## Context

The NLP phase produces a structured mission representation consumed by future
modules whose internals are unknown. Someone has to own the schema.

## Decision

The **producing** module defines, versions, documents, and tests its output
contract. For Phase 1 this is `mission-state/v1`, owned by `nlp/` and
specified in `nlp/spec/FUTURE_MODULE_INTERFACES.md`. The contract is exposed as
Pydantic models plus a JSON Schema export. `docs/integration/` indexes
contracts but does not define them.

Consumers may depend only on the published contract. Breaking changes require
a new major version (`mission-state/v2`) and an ADR. Contracts encode the
**minimum** stable interface; no assumptions about consumer implementation
details (coordinates, ROS topics, allocation algorithms) are baked in.

## Consequences

- Spatial/temporal entities in `mission-state/v1` are symbolic (named zones,
  routes, windows), not geometric — geometry belongs to later phases.
- Contract tests live in the producing module and must pass before the
  contract is declared frozen.
