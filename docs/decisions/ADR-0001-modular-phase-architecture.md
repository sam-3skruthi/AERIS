# ADR-0001 — Modular phase-wise architecture with versioned contracts

- **Status:** Accepted
- **Date:** 2026-09-20

## Context

The UAV swarm programme spans six research areas (NLP, CV, MARL, comms, edge,
integration). Building them together would make each unresearchable and
untestable in isolation, and would let later-phase assumptions leak into
earlier phases.

## Decision

Each phase is an independent module directory with its own specs, code, tests,
data, experiments, and decision log. Modules interact **only** through
explicit, versioned, typed contracts. A phase ends at its contract. Future
module directories contain a README only until their phase begins.

## Consequences

- Phase 1 must not implement any later-phase component.
- Cross-module design happens at the contract level (see ADR-0002).
- Integration (Phase 6) composes contracts; it does not redesign modules.
