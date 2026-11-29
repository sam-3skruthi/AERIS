# Related-work matrix (verified 2026-11-23; abstract-level only)

Method: each URL was fetched and title/authors/date/abstract read. **Full texts were not read**, so
the columns below record only what the abstracts state. "—" = not stated in the abstract (NOT "absent").
The matrix supports positioning, not a novelty claim.

| Work (bib key) | Domain | NL input | Multi-turn revision | Deterministic validation | Typed state / transactions | Evaluation stated in abstract |
|---|---|---|---|---|---|---|
| PEACE (uysal2026peace) | UAV (PX4) | mission planning by LLM | — | constraint enforcement layer (altitude, geofence) | — | SITL feasibility in Gazebo |
| STL translation+repair (ping2026stl) | UAV | NL→STL | — | MILP diagnosis + LLM repair of infeasible specs | — | simulation + real flights |
| UAVGENT (zhang2026uavgent) | multi-drone | NL instructions | LLM supervisor updates references | — | — | theoretical tracking guarantee |
| NeLV (yuan2025nelv) | UAV (position) | NL missions | — | — | — | 3 use-case demonstrations |
| XR-Uhura (zagara2026xruhura) | model-based plans (not UAV-specific) | NL | interactive plan repair | formal verification by planners | — | — |
| ReacTOD (lin2026reactod) | dialogue state tracking | utterances | incremental state prediction | symbolic validator per state update | dialogue state | zero-shot JGA on MultiWOZ 2.1 / SGD |
| MultiTurnInstruct (han2025entangled) | instruction following | multi-turn | entangled/conflicting instructions | — | — | ~1.1K human-in-the-loop conversations |
| Turnback DST (kim2021ohmymistake) | DST | utterances | user changes mind | — | dialogue state | DST performance drop |
| MultiWOZ 2.1 (eric2019multiwoz21) | DST dataset | utterances | multi-turn | — | dialogue state | DST baselines |

## What can honestly be said
- Individual ingredients (LLM interpretation, downstream constraint checking, state tracking with
  symbolic validation, conflicting multi-turn instructions) appear in the works above.
- From abstracts alone we found no single work combining *typed multi-turn mission-state revision for UAV
  swarms with a transactional commit/reject model and an unsafe-commit metric*. **This is an absence of
  evidence from a limited search (3 web queries + 9 abstracts), not a proof of novelty.** A systematic
  review (IEEE Xplore, ACM DL, Scopus, Google Scholar; ICRA/IROS/AAAI/ACL venues) is still required.
