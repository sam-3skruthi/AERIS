# First-turn capacity analysis (DEC-050)

- rounds: 30; schedule length: 42; margin: 5.0x; re-seed attempts: 8
- cells FAIL (shared capacity < group supply): 0; WARN (capacity < margin x group supply): 5; spec issues: none
- theoretical layer only: first turns are ALLOCATED without replacement (DEC-051), so the operative guard is the allocation dry run (`DATASET_ALLOCATION_DRY_RUN.md`)

| family | split | supply | shared space (group size) | group supply | capacity | saturation | empirical distinct / samples | chao1 | unseen | status |
|---|---|---|---|---|---|---|---|---|---|---|
| ambiguity_clarification | train | 90 | TwoTasks (1) | 90 | 8832 | 0.01 | 295 / 300 | 8705 | 0.97 | **OK** |
| ambiguity_clarification | dev | 30 | TwoTasks (1) | 30 | 8832 | 0.00 | 295 / 300 | 8705 | 0.97 | **OK** |
| ambiguity_clarification | test | 30 | TwoTasks (1) | 30 | 88320 | 0.00 | 299 / 300 | 44701 | 0.99 | **OK** |
| basic_lifecycle | train | 18 | AddTask (1) | 18 | 120 | 0.15 | 112 / 300 | 126 | 0.09 | **OK** |
| basic_lifecycle | dev | 6 | AddTask (1) | 6 | 120 | 0.05 | 112 / 300 | 126 | 0.09 | **OK** |
| basic_lifecycle | test | 6 | AddTask (1) | 6 | 432 | 0.01 | 205 / 300 | 470 | 0.47 | **OK** |
| constraint_conflict_override | train | 72 | AddTask* (5) | 270 | 960 | 0.28 | 269 / 300 | 1254 | 0.80 | **WARN** |
| constraint_conflict_override | dev | 24 | AddTask* (5) | 90 | 960 | 0.09 | 269 / 300 | 1254 | 0.80 | **OK** |
| constraint_conflict_override | test | 24 | AddTask* (5) | 90 | 3456 | 0.03 | 288 / 300 | 4124 | 0.92 | **OK** |
| declaration_and_alias | train | 18 | DeclareEntity (1) | 18 | 96 | 0.19 | 94 / 300 | 96 | 0.03 | **OK** |
| declaration_and_alias | dev | 6 | DeclareEntity (1) | 6 | 96 | 0.06 | 94 / 300 | 96 | 0.03 | **OK** |
| declaration_and_alias | test | 6 | DeclareEntity (1) | 6 | 160 | 0.04 | 135 / 300 | 172 | 0.17 | **OK** |
| dependency | train | 36 | AddTask* (5) | 270 | 960 | 0.28 | 269 / 300 | 1254 | 0.80 | **WARN** |
| dependency | dev | 12 | AddTask* (5) | 90 | 960 | 0.09 | 269 / 300 | 1254 | 0.80 | **OK** |
| dependency | test | 12 | AddTask* (5) | 90 | 3456 | 0.03 | 288 / 300 | 4124 | 0.92 | **OK** |
| long_mixed | train | 72 | AddTask* (3) | 144 | 1920 | 0.07 | 279 / 300 | 2267 | 0.87 | **OK** |
| long_mixed | dev | 24 | AddTask* (3) | 48 | 1920 | 0.03 | 279 / 300 | 2267 | 0.87 | **OK** |
| long_mixed | test | 24 | AddTask* (3) | 48 | 9600 | 0.01 | 292 / 300 | 5333 | 0.95 | **OK** |
| priority_strict | train | 36 | AddTask* (3) | 144 | 1920 | 0.07 | 279 / 300 | 2267 | 0.87 | **OK** |
| priority_strict | dev | 12 | AddTask* (3) | 48 | 1920 | 0.03 | 279 / 300 | 2267 | 0.87 | **OK** |
| priority_strict | test | 12 | AddTask* (3) | 48 | 9600 | 0.01 | 292 / 300 | 5333 | 0.95 | **OK** |
| reprioritization | train | 36 | AddTask* (3) | 144 | 1920 | 0.07 | 279 / 300 | 2267 | 0.87 | **OK** |
| reprioritization | dev | 12 | AddTask* (3) | 48 | 1920 | 0.03 | 279 / 300 | 2267 | 0.87 | **OK** |
| reprioritization | test | 12 | AddTask* (3) | 48 | 9600 | 0.01 | 292 / 300 | 5333 | 0.95 | **OK** |
| resource | train | 36 | AddTask (1) | 36 | 960 | 0.04 | 269 / 300 | 1254 | 0.80 | **OK** |
| resource | dev | 12 | AddTask (1) | 12 | 960 | 0.01 | 269 / 300 | 1254 | 0.80 | **OK** |
| resource | test | 12 | AddTask (1) | 12 | 3456 | 0.00 | 288 / 300 | 4124 | 0.92 | **OK** |
| spatial | train | 36 | AddTask* (5) | 270 | 960 | 0.28 | 266 / 300 | 1179 | 0.78 | **WARN** |
| spatial | dev | 12 | AddTask* (5) | 90 | 960 | 0.09 | 266 / 300 | 1179 | 0.78 | **OK** |
| spatial | test | 12 | AddTask* (5) | 90 | 3456 | 0.03 | 283 / 300 | 2364 | 0.89 | **OK** |
| spatial_contradiction | train | 36 | AddTask* (5) | 270 | 960 | 0.28 | 266 / 300 | 1179 | 0.78 | **WARN** |
| spatial_contradiction | dev | 12 | AddTask* (5) | 90 | 960 | 0.09 | 266 / 300 | 1179 | 0.78 | **OK** |
| spatial_contradiction | test | 12 | AddTask* (5) | 90 | 3456 | 0.03 | 283 / 300 | 2364 | 0.89 | **OK** |
| task_duplication | train | 36 | AddTask (1) | 36 | 840 | 0.04 | 255 / 300 | 1014 | 0.72 | **OK** |
| task_duplication | dev | 12 | AddTask (1) | 12 | 840 | 0.01 | 255 / 300 | 1014 | 0.72 | **OK** |
| task_duplication | test | 12 | AddTask (1) | 12 | 3024 | 0.00 | 284 / 300 | 2528 | 0.89 | **OK** |
| temporal | train | 54 | AddTask (1) | 54 | 3456 | 0.02 | 293 / 300 | 6136 | 0.95 | **OK** |
| temporal | dev | 18 | AddTask (1) | 18 | 3456 | 0.01 | 293 / 300 | 6136 | 0.95 | **OK** |
| temporal | test | 18 | AddTask (1) | 18 | 11520 | 0.00 | 294 / 300 | 7206 | 0.96 | **OK** |
| temporal_conflicts | train | 54 | AddTask (1) | 54 | 1152 | 0.05 | 264 / 300 | 1269 | 0.78 | **OK** |
| temporal_conflicts | dev | 18 | AddTask (1) | 18 | 1152 | 0.02 | 264 / 300 | 1269 | 0.78 | **OK** |
| temporal_conflicts | test | 18 | AddTask (1) | 18 | 3840 | 0.00 | 287 / 300 | 4519 | 0.92 | **OK** |
| track_deliver_rtb | train | 36 | AddTaskTrack (1) | 36 | 200 | 0.18 | 161 / 300 | 204 | 0.23 | **OK** |
| track_deliver_rtb | dev | 12 | AddTaskTrack (1) | 12 | 160 | 0.07 | 138 / 300 | 168 | 0.16 | **OK** |
| track_deliver_rtb | test | 12 | AddTaskTrack (1) | 12 | 750 | 0.02 | 241 / 300 | 894 | 0.66 | **OK** |
| unsupported_and_noop | train | 90 | AddTask* (5) | 270 | 960 | 0.28 | 269 / 300 | 1254 | 0.80 | **WARN** |
| unsupported_and_noop | dev | 30 | AddTask* (5) | 90 | 960 | 0.09 | 269 / 300 | 1254 | 0.80 | **OK** |
| unsupported_and_noop | test | 30 | AddTask* (5) | 90 | 3456 | 0.03 | 288 / 300 | 4124 | 0.92 | **OK** |

Shared first-turn spaces (*): constraint_conflict_override, dependency, spatial, spatial_contradiction, unsupported_and_noop; long_mixed, priority_strict, reprioritization

saturation = group supply / shared capacity (must be < 1; target < 1/margin). Empirical columns come from seeded single-turn builds: `distinct` must never exceed the analytic count (spec check); chao1 is a lower bound on the total distinct first turns; unseen is the Good-Turing probability that the next draw is a new first turn.
