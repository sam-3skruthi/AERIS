# Final-schedule allocation dry run (DEC-051)

- master seed: 20260922; dialogues: 1260; pools: 56
- pools FAIL (distinct < required): 0; WARN (headroom ratio < 2.0): 0; PASS: 56
- first-turn duplicates under allocation: **0** (allocation without replacement excludes every used key)

Totals over all pools. Two different things are counted: DIGIT VECTORS (points of the mixed-radix candidate grid) and DISTINCT FIRST TURNS (realized keys):

- valid digit vectors V = 116082 = allocated 1260 + skipped 27 + untouched 114795
- distinct first turns D = 109026 (exact enumeration); required = 1260; remaining distinct after allocation = D - allocated = 107766
- V >= D because several digit vectors can render the same first turn (e.g. two priority words sharing one short form). A vector that renders an already-issued key is *skipped* when reached; vectors never reached are *untouched* (they include such duplicates too, so untouched is not a count of distinct first turns).

| pool (space | split | held flags) | theoretical | valid V | distinct D | required | allocated | skipped | untouched | remaining distinct | headroom | ratio | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ambiguity_clarification|dev|lex=0|pat=0 | 8832 | 8832 | 8832 | 30 | 30 | 0 | 8802 | 8802 | 8802 | 294.4 | **PASS** |
| ambiguity_clarification|test|lex=0|pat=0 | 88320 | 8832 | 8832 | 9 | 9 | 0 | 8823 | 8823 | 8823 | 981.3 | **PASS** |
| ambiguity_clarification|test|lex=0|pat=1 | 88320 | 13248 | 13248 | 9 | 9 | 0 | 13239 | 13239 | 13239 | 1472.0 | **PASS** |
| ambiguity_clarification|test|lex=1|pat=0 | 88320 | 8832 | 8832 | 5 | 5 | 0 | 8827 | 8827 | 8827 | 1766.4 | **PASS** |
| ambiguity_clarification|test|lex=1|pat=1 | 88320 | 13248 | 13248 | 7 | 7 | 0 | 13241 | 13241 | 13241 | 1892.6 | **PASS** |
| ambiguity_clarification|train|lex=0|pat=0 | 8832 | 8832 | 8832 | 90 | 90 | 0 | 8742 | 8742 | 8742 | 98.1 | **PASS** |
| basic_lifecycle|dev|lex=0|pat=0 | 120 | 120 | 120 | 6 | 6 | 0 | 114 | 114 | 114 | 20.0 | **PASS** |
| basic_lifecycle|test|lex=0|pat=0 | 384 | 120 | 120 | 4 | 4 | 0 | 116 | 116 | 116 | 30.0 | **PASS** |
| basic_lifecycle|test|lex=0|pat=1 | 384 | 96 | 96 | 1 | 1 | 0 | 95 | 95 | 95 | 96.0 | **PASS** |
| basic_lifecycle|test|lex=1|pat=0 | 384 | 120 | 120 | 1 | 1 | 0 | 119 | 119 | 119 | 120.0 | **PASS** |
| basic_lifecycle|train|lex=0|pat=0 | 120 | 120 | 120 | 18 | 18 | 3 | 99 | 102 | 102 | 6.7 | **PASS** |
| constraint_conflict_override+dependency+spatial+spatial_contradiction+unsupported_and_noop|dev|lex=0|pat=0 | 960 | 960 | 960 | 90 | 90 | 1 | 869 | 870 | 870 | 10.7 | **PASS** |
| constraint_conflict_override+dependency+spatial+spatial_contradiction+unsupported_and_noop|test|lex=0|pat=0 | 3072 | 960 | 960 | 20 | 20 | 0 | 940 | 940 | 940 | 48.0 | **PASS** |
| constraint_conflict_override+dependency+spatial+spatial_contradiction+unsupported_and_noop|test|lex=0|pat=1 | 3072 | 768 | 696 | 23 | 23 | 0 | 745 | 673 | 673 | 30.3 | **PASS** |
| constraint_conflict_override+dependency+spatial+spatial_contradiction+unsupported_and_noop|test|lex=1|pat=0 | 3072 | 960 | 960 | 21 | 21 | 0 | 939 | 939 | 939 | 45.7 | **PASS** |
| constraint_conflict_override+dependency+spatial+spatial_contradiction+unsupported_and_noop|test|lex=1|pat=1 | 3072 | 768 | 696 | 26 | 26 | 0 | 742 | 670 | 670 | 26.8 | **PASS** |
| constraint_conflict_override+dependency+spatial+spatial_contradiction+unsupported_and_noop|train|lex=0|pat=0 | 960 | 960 | 960 | 270 | 270 | 10 | 680 | 690 | 690 | 3.6 | **PASS** |
| declaration_and_alias|dev|lex=0|pat=0 | 80 | 96 | 96 | 6 | 6 | 0 | 90 | 90 | 90 | 16.0 | **PASS** |
| declaration_and_alias|test|lex=0|pat=0 | 144 | 96 | 96 | 3 | 3 | 0 | 93 | 93 | 93 | 32.0 | **PASS** |
| declaration_and_alias|test|lex=0|pat=1 | 144 | 64 | 64 | 3 | 3 | 0 | 61 | 61 | 61 | 21.3 | **PASS** |
| declaration_and_alias|train|lex=0|pat=0 | 80 | 96 | 96 | 18 | 18 | 0 | 78 | 78 | 78 | 5.3 | **PASS** |
| long_mixed+priority_strict+reprioritization|dev|lex=0|pat=0 | 1920 | 2304 | 1848 | 48 | 48 | 1 | 2255 | 1800 | 1800 | 38.5 | **PASS** |
| long_mixed+priority_strict+reprioritization|test|lex=0|pat=0 | 9600 | 2304 | 1848 | 10 | 10 | 0 | 2294 | 1838 | 1838 | 184.8 | **PASS** |
| long_mixed+priority_strict+reprioritization|test|lex=0|pat=1 | 9600 | 1536 | 960 | 9 | 9 | 0 | 1527 | 951 | 951 | 106.7 | **PASS** |
| long_mixed+priority_strict+reprioritization|test|lex=1|pat=0 | 9600 | 2304 | 1848 | 13 | 13 | 0 | 2291 | 1835 | 1835 | 142.2 | **PASS** |
| long_mixed+priority_strict+reprioritization|test|lex=1|pat=1 | 9600 | 1536 | 960 | 16 | 16 | 0 | 1520 | 944 | 944 | 60.0 | **PASS** |
| long_mixed+priority_strict+reprioritization|train|lex=0|pat=0 | 1920 | 2304 | 1848 | 144 | 144 | 2 | 2158 | 1704 | 1704 | 12.8 | **PASS** |
| resource|dev|lex=0|pat=0 | 960 | 960 | 960 | 12 | 12 | 0 | 948 | 948 | 948 | 80.0 | **PASS** |
| resource|test|lex=0|pat=0 | 3072 | 960 | 960 | 1 | 1 | 0 | 959 | 959 | 959 | 960.0 | **PASS** |
| resource|test|lex=0|pat=1 | 3072 | 768 | 696 | 2 | 2 | 0 | 766 | 694 | 694 | 348.0 | **PASS** |
| resource|test|lex=1|pat=0 | 3072 | 960 | 960 | 6 | 6 | 0 | 954 | 954 | 954 | 160.0 | **PASS** |
| resource|test|lex=1|pat=1 | 3072 | 768 | 696 | 3 | 3 | 0 | 765 | 693 | 693 | 232.0 | **PASS** |
| resource|train|lex=0|pat=0 | 960 | 960 | 960 | 36 | 36 | 0 | 924 | 924 | 924 | 26.7 | **PASS** |
| task_duplication|dev|lex=0|pat=0 | 840 | 840 | 840 | 12 | 12 | 0 | 828 | 828 | 828 | 70.0 | **PASS** |
| task_duplication|test|lex=0|pat=0 | 2688 | 840 | 840 | 3 | 3 | 0 | 837 | 837 | 837 | 280.0 | **PASS** |
| task_duplication|test|lex=0|pat=1 | 2688 | 672 | 600 | 2 | 2 | 0 | 670 | 598 | 598 | 300.0 | **PASS** |
| task_duplication|test|lex=1|pat=0 | 2688 | 840 | 840 | 2 | 2 | 0 | 838 | 838 | 838 | 420.0 | **PASS** |
| task_duplication|test|lex=1|pat=1 | 2688 | 672 | 600 | 5 | 5 | 0 | 667 | 595 | 595 | 120.0 | **PASS** |
| task_duplication|train|lex=0|pat=0 | 840 | 840 | 840 | 36 | 36 | 9 | 795 | 804 | 804 | 23.3 | **PASS** |
| temporal_conflicts|dev|lex=0|pat=0 | 1152 | 1152 | 960 | 18 | 18 | 0 | 1134 | 942 | 942 | 53.3 | **PASS** |
| temporal_conflicts|test|lex=0|pat=0 | 3456 | 1152 | 960 | 2 | 2 | 0 | 1150 | 958 | 958 | 480.0 | **PASS** |
| temporal_conflicts|test|lex=0|pat=1 | 3456 | 768 | 696 | 8 | 8 | 0 | 760 | 688 | 688 | 87.0 | **PASS** |
| temporal_conflicts|test|lex=1|pat=0 | 3456 | 1152 | 960 | 3 | 3 | 0 | 1149 | 957 | 957 | 320.0 | **PASS** |
| temporal_conflicts|test|lex=1|pat=1 | 3456 | 768 | 696 | 5 | 5 | 0 | 763 | 691 | 691 | 139.2 | **PASS** |
| temporal_conflicts|train|lex=0|pat=0 | 1152 | 1152 | 960 | 54 | 54 | 1 | 1097 | 906 | 906 | 17.8 | **PASS** |
| temporal|dev|lex=0|pat=0 | 3456 | 3456 | 2880 | 18 | 18 | 0 | 3438 | 2862 | 2862 | 160.0 | **PASS** |
| temporal|test|lex=0|pat=0 | 10368 | 3456 | 2880 | 4 | 4 | 0 | 3452 | 2876 | 2876 | 720.0 | **PASS** |
| temporal|test|lex=0|pat=1 | 10368 | 2304 | 2088 | 7 | 7 | 0 | 2297 | 2081 | 2081 | 298.3 | **PASS** |
| temporal|test|lex=1|pat=0 | 10368 | 3456 | 2880 | 3 | 3 | 0 | 3453 | 2877 | 2877 | 960.0 | **PASS** |
| temporal|test|lex=1|pat=1 | 10368 | 2304 | 2088 | 4 | 4 | 0 | 2300 | 2084 | 2084 | 522.0 | **PASS** |
| temporal|train|lex=0|pat=0 | 3456 | 3456 | 2880 | 54 | 54 | 0 | 3402 | 2826 | 2826 | 53.3 | **PASS** |
| track_deliver_rtb|dev|lex=0|pat=0 | 160 | 160 | 160 | 12 | 12 | 0 | 148 | 148 | 148 | 13.3 | **PASS** |
| track_deliver_rtb|test|lex=0|pat=0 | 750 | 200 | 200 | 6 | 6 | 0 | 194 | 194 | 194 | 33.3 | **PASS** |
| track_deliver_rtb|test|lex=0|pat=1 | 750 | 300 | 300 | 2 | 2 | 0 | 298 | 298 | 298 | 150.0 | **PASS** |
| track_deliver_rtb|test|lex=1|pat=1 | 750 | 150 | 150 | 4 | 4 | 0 | 146 | 146 | 146 | 37.5 | **PASS** |
| track_deliver_rtb|train|lex=0|pat=0 | 200 | 200 | 200 | 36 | 36 | 0 | 164 | 164 | 164 | 5.6 | **PASS** |

theoretical = analytic product of the declared first-step factors (capacity.py); valid V = digit vectors the builder exposes (radix product); distinct D = distinct realized first-turn keys (exact enumeration; '-' if not enumerated, then D := V as an upper bound); required = dialogues whose seed maps to the pool (attempt 0); allocated = candidates issued (one per required dialogue); skipped = vectors realized and rejected because their key was already issued; untouched = V - allocated - skipped; remaining distinct = D - allocated; headroom = D - required; status FAIL if D < required, WARN if D / required < 2.0, else PASS.
