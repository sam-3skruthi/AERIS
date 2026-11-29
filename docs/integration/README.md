# Cross-module integration

Modules communicate only through versioned contracts owned by the producing
module (ADR-0002). This directory is an **index**; contract definitions live in
the owning module.

| Contract | Version | Producer | Consumers (future) | Definition |
|---|---|---|---|---|
| Mission state | `mission-state/v1` (draft) | `nlp/` | `ml/` (allocation/planning), `integration/` | `nlp/spec/FUTURE_MODULE_INTERFACES.md`; code: `nlp/src/missionstate/schema/` |

Future contracts (perception, allocation, comms messages, edge profiles) are
defined when their phase starts. Nothing about them is assumed now.
