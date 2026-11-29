# Title, abstract and keywords

Extracted from `source/manuscript.tex`; the manuscript is authoritative.

## Title
Transactional Natural-Language Mission Revision for Multi-UAV Missions: A Typed-State Framework and Evaluation

## Abstract
Revising a UAV mission in natural language requires resolving references to earlier turns and detecting conflicts with standing instructions. We present a typed-state framework in which a language model only reads each turn, while deterministic reference resolution, seventeen validation checks covering eight conflict classes and a versioned state engine decide what is committed. We evaluate a rule interpreter and a local 4B-parameter model on the 1,569-turn test split of a synthetic benchmark. Its gold labels come from the same deterministic pipeline and are not independent human ground truth. On the pre-declared primary endpoint, pronoun coreference, per-turn state agreement is higher with dialogue context (+0.090, 95 % CI [0.038, 0.141], Holm-adjusted p=0.003), but overall agreement does not differ significantly (0.516 vs 0.505, p=0.16). As run, the contextual system made unsafe commits on 20 of the 300 turns that should not be applied, against 2 without context (post-hoc exact McNemar p=1.2× 10⁻⁴). Nine of the 20 stem from a validator-policy defect in our harness; post-hoc re-scoring gives 11 vs 2 (p=0.022). In those 11 the model's reading was mis-structured and permissive code accepted it. The context-free system detected none of those conflicts; it asked for clarification or declared the request unsupported. The code can also turn a prohibition into a positive task: of four saved cases, three are wrong commits that the unsafe-commit measure does not count. No human annotation or linguistic validation, flight or simulation was performed. The results show internal agreement and engineering feasibility, not operational safety.

*(247 words. Check the venue's abstract limit.)*

## Keywords
natural-language interfaces, multi-UAV missions, dialogue state, conflict detection, neuro-symbolic systems
