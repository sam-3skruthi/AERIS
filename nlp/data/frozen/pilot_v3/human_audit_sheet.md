# Human audit sheet

- seed: 0; per (family, split) cell: 20; items: 349; self-consistency repeats: 35
- Answer every question Y / N / NA. A single N makes the turn a *finding*.
- Findings are fixed in the generator/templates and the dataset regenerated; labels are never edited by hand (DEC-047).

## Checklist

- **Q1** Does the utterance express exactly the structured step's intent (no more, no less)?
- **Q2** Is every entity/task the step refers to identifiable from the dialogue so far?
- **Q3** Is the gold operation (and atomic operation set) what a competent operator means?
- **Q4** Is the verdict correct (VALID / NEEDS_CLARIFICATION / UNSUPPORTED / INVALID)?
- **Q5** If INVALID: is every listed conflict type genuinely present, none missing?
- **Q6** If NEEDS_CLARIFICATION: are the candidates exactly the plausible referents?
- **Q7** Is the expected state diff the correct consequence of the request?
- **Q8** Are the category / hard-set labels justified by this utterance alone?
- **Q9** Is the wording natural enough for a human operator (not gibberish)?

## Cells (family / split -> sampled turns)

- ambiguity_clarification / dev: 7
- ambiguity_clarification / test: 7
- ambiguity_clarification / train: 14
- basic_lifecycle / dev: 5
- basic_lifecycle / test: 5
- basic_lifecycle / train: 10
- constraint_conflict_override / dev: 5
- constraint_conflict_override / test: 5
- constraint_conflict_override / train: 9
- declaration_and_alias / dev: 5
- declaration_and_alias / test: 5
- declaration_and_alias / train: 10
- dependency / dev: 5
- dependency / test: 5
- dependency / train: 10
- long_mixed / dev: 13
- long_mixed / test: 13
- long_mixed / train: 20
- priority_strict / dev: 6
- priority_strict / test: 6
- priority_strict / train: 12
- reprioritization / dev: 7
- reprioritization / test: 7
- reprioritization / train: 14
- resource / dev: 4
- resource / test: 4
- resource / train: 8
- spatial / dev: 5
- spatial / test: 5
- spatial / train: 10
- spatial_contradiction / dev: 5
- spatial_contradiction / test: 5
- spatial_contradiction / train: 10
- temporal / dev: 4
- temporal / test: 4
- temporal / train: 8
- temporal_conflicts / dev: 6
- temporal_conflicts / test: 6
- temporal_conflicts / train: 12
- track_deliver_rtb / dev: 6
- track_deliver_rtb / test: 6
- track_deliver_rtb / train: 12
- unsupported_and_noop / dev: 6
- unsupported_and_noop / test: 6
- unsupported_and_noop / train: 12

## Items

### A001 `D00048.t01` (dev, turn 1)

- **utterance**: Monitor Zone U and patrol Zone S.
- **step**: ADD task monitor @ Z-U (declares Z-U) ; ADD task patrol @ Z-S (declares Z-S)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A002 `D00048.t02` (dev, turn 2)

- **utterance**: Move that one to Zone N.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A003 `D00048.t03` (dev, turn 3)

- **utterance**: I mean the last one.
- **step**: ANSWER 'the last one' -> MODIFY T-2 target -> Z-N (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A004 `D00048.t04` (dev, turn 4)

- **utterance**: Make the other one the top priority.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A005 `D00048.t05` (dev, turn 5)

- **utterance**: Search Radar Dome, then check Coastal Hangar.
- **step**: ADD task search @ S-RADAR-DOME (declares S-RADAR-DOME) ; ADD task inspect @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A006 `D00048.t06` (dev, turn 6)

- **utterance**: On second thought, move that one to Zone P.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A007 `D00048.t07` (dev, turn 7)

- **utterance**: I mean the last one.
- **step**: ANSWER 'the last one' -> MODIFY T-4 target -> Z-P (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A008 `D00018.t01` (test, turn 1)

- **utterance**: First keep an eye on Zone P; after that circle Zone K (also known as sector kilo).
- **step**: ADD task monitor @ Z-P (declares Z-P) ; ADD task patrol @ Z-K (declares Z-K)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A009 `D00018.t02` (test, turn 2)

- **utterance**: Change of plan: redirect that one over to Zone N.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A010 `D00018.t03` (test, turn 3)

- **utterance**: Sorry - T-1.
- **step**: ANSWER 'T-1' -> MODIFY T-1 target -> Z-N (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference', 'ood_pattern'] hard_sets=['hard_clarification_continuation', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A011 `D00018.t04` (test, turn 4)

- **utterance**: Mark the other one the main target now.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A012 `D00018.t05` (test, turn 5)

- **utterance**: Circle Quarry Depot - and examine Coastal Hangar as well.
- **step**: ADD task patrol @ S-QUARRY (declares S-QUARRY) ; ADD task inspect @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A013 `D00018.t06` (test, turn 6)

- **utterance**: Change of plan: relocate that one over to Zone L (also known as sector lima).
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A014 `D00018.t07` (test, turn 7)

- **utterance**: Sorry - the last one.
- **step**: ANSWER 'the last one' -> MODIFY T-4 target -> Z-L (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference', 'ood_pattern'] hard_sets=['hard_clarification_continuation', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A015 `D00003.t01` (train, turn 1)

- **utterance**: Patrol Zone F, then patrol Zone E.
- **step**: ADD task patrol @ Z-F (declares Z-F) ; ADD task patrol @ Z-E (declares Z-E)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A016 `D00003.t02` (train, turn 2)

- **utterance**: Move that one to Zone G.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A017 `D00003.t03` (train, turn 3)

- **utterance**: The last one.
- **step**: ANSWER 'the last one' -> MODIFY T-2 target -> Z-G (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A018 `D00003.t04` (train, turn 4)

- **utterance**: Make the other one the highest priority now.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A019 `D00003.t05` (train, turn 5)

- **utterance**: Watch Grain Silo and check Rail Yard.
- **step**: ADD task monitor @ S-GRAIN-SILO (declares S-GRAIN-SILO) ; ADD task inspect @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A020 `D00003.t06` (train, turn 6)

- **utterance**: On second thought, move that one to Zone H.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A021 `D00003.t07` (train, turn 7)

- **utterance**: Grain Silo.
- **step**: ANSWER 'Grain Silo' -> MODIFY T-3 target -> Z-H (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A022 `D00033.t01` (train, turn 1)

- **utterance**: Monitor Zone F, then patrol Zone G.
- **step**: ADD task monitor @ Z-F (declares Z-F) ; ADD task patrol @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A023 `D00033.t02` (train, turn 2)

- **utterance**: Move that one to Zone B (also known as sector bravo).
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A024 `D00033.t03` (train, turn 3)

- **utterance**: I mean T-2.
- **step**: ANSWER 'T-2' -> MODIFY T-2 target -> Z-B (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A025 `D00033.t04` (train, turn 4)

- **utterance**: Actually, make the other one the top priority.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A026 `D00033.t05` (train, turn 5)

- **utterance**: Patrol West Station and check South Bridge.
- **step**: ADD task patrol @ S-WEST (declares S-WEST) ; ADD task inspect @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A027 `D00033.t06` (train, turn 6)

- **utterance**: On second thought, move that one to Zone A (also known as sector alpha).
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A028 `D00033.t07` (train, turn 7)

- **utterance**: The West Station patrol.
- **step**: ANSWER 'the West Station patrol' -> MODIFY T-3 target -> Z-A (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A029 `D00045.t01` (dev, turn 1)

- **utterance**: I want you to search Zone N.
- **step**: ADD task search @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A030 `D00045.t02` (dev, turn 2)

- **utterance**: Inspect Coastal Hangar.
- **step**: ADD task inspect @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A031 `D00045.t03` (dev, turn 3)

- **utterance**: Make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A032 `D00045.t04` (dev, turn 4)

- **utterance**: On second thought, move the Zone N search to Zone K (also known as sector kilo).
- **step**: MODIFY T-1 target -> Z-K (ref 'the Zone N search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A033 `D00045.t05` (dev, turn 5)

- **utterance**: Cancel the Coastal Hangar inspection.
- **step**: REMOVE T-2 (ref 'the Coastal Hangar inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A034 `D00015.t01` (test, turn 1)

- **utterance**: Zone S, search it.
- **step**: ADD task search @ Z-S (declares Z-S)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A035 `D00015.t02` (test, turn 2)

- **utterance**: Go ahead and patrol Harbour Mast (also known as the mast).
- **step**: ADD task patrol @ S-HARBOUR (declares S-HARBOUR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A036 `D00015.t03` (test, turn 3)

- **utterance**: Make that the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A037 `D00015.t04` (test, turn 4)

- **utterance**: Change of plan: move the Zone S search over to Zone R.
- **step**: MODIFY T-1 target -> Z-R (ref 'the Zone S search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A038 `D00015.t05` (test, turn 5)

- **utterance**: We no longer need the Harbour Mast patrol; cancel it.
- **step**: REMOVE T-2 (ref 'the Harbour Mast patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A039 `D00000.t01` (train, turn 1)

- **utterance**: Zone G: search.
- **step**: ADD task search @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A040 `D00000.t02` (train, turn 2)

- **utterance**: Survey Water Plant.
- **step**: ADD task survey @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A041 `D00000.t03` (train, turn 3)

- **utterance**: Make that the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A042 `D00000.t04` (train, turn 4)

- **utterance**: On second thought, move the Zone G search to Zone B (also known as sector bravo).
- **step**: MODIFY T-1 target -> Z-B (ref 'the Zone G search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A043 `D00000.t05` (train, turn 5)

- **utterance**: Forget it, drop the Water Plant survey.
- **step**: REMOVE T-2 (ref 'the Water Plant survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A044 `D00030.t01` (train, turn 1)

- **utterance**: Also, search Zone C.
- **step**: ADD task search @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A045 `D00030.t02` (train, turn 2)

- **utterance**: Inspect Water Plant.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A046 `D00030.t03` (train, turn 3)

- **utterance**: Make that the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A047 `D00030.t04` (train, turn 4)

- **utterance**: On second thought, move the Zone C search to Zone G.
- **step**: MODIFY T-1 target -> Z-G (ref 'the Zone C search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A048 `D00030.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Water Plant inspection.
- **step**: REMOVE T-2 (ref 'the Water Plant inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A049 `D00047.t01` (dev, turn 1)

- **utterance**: Also, watch Zone N.
- **step**: ADD task monitor @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A050 `D00047.t02` (dev, turn 2)

- **utterance**: Do not enter Zone Q.
- **step**: ADD constraint avoid_zone @ Z-Q
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A051 `D00047.t03` (dev, turn 3)

- **utterance**: Enter Zone Q for 30 seconds.
- **step**: ADD task traverse @ Z-Q window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A052 `D00047.t04` (dev, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A053 `D00047.t05` (dev, turn 5)

- **utterance**: Enter Zone Q.
- **step**: ADD task traverse @ Z-Q
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A054 `D00017.t01` (test, turn 1)

- **utterance**: I want you to take a look at Zone K (also known as sector kilo).
- **step**: ADD task inspect @ Z-K (declares Z-K)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A055 `D00017.t02` (test, turn 2)

- **utterance**: Stay out of Zone L (also known as sector lima).
- **step**: ADD constraint avoid_zone @ Z-L
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A056 `D00017.t03` (test, turn 3)

- **utterance**: Please head to Zone L for 30 seconds.
- **step**: ADD task traverse @ Z-L window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_temporal', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A057 `D00017.t04` (test, turn 4)

- **utterance**: Waive that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A058 `D00017.t05` (test, turn 5)

- **utterance**: I want you to head to Zone L.
- **step**: ADD task traverse @ Z-L
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A059 `D00002.t01` (train, turn 1)

- **utterance**: Check Zone H.
- **step**: ADD task inspect @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A060 `D00002.t02` (train, turn 2)

- **utterance**: Do not enter Zone C.
- **step**: ADD constraint avoid_zone @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A061 `D00002.t03` (train, turn 3)

- **utterance**: Please enter Zone C for 30 seconds.
- **step**: ADD task traverse @ Z-C window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A062 `D00002.t04` (train, turn 4)

- **utterance**: Override that restriction; enter Zone C for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-C window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A063 `D00032.t01` (train, turn 1)

- **utterance**: Scan Zone I.
- **step**: ADD task survey @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A064 `D00032.t02` (train, turn 2)

- **utterance**: Important: avoid Zone G.
- **step**: ADD constraint avoid_zone @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A065 `D00032.t03` (train, turn 3)

- **utterance**: Fly to Zone G for 30 seconds.
- **step**: ADD task traverse @ Z-G window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A066 `D00032.t04` (train, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A067 `D00032.t05` (train, turn 5)

- **utterance**: I want you to enter Zone G.
- **step**: ADD task traverse @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A068 `D00046.t01` (dev, turn 1)

- **utterance**: There is a new structure called River Bridge.
- **step**: DECLARE entity S-RIVER (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A069 `D00046.t02` (dev, turn 2)

- **utterance**: I want you to patrol River Bridge.
- **step**: ADD task patrol @ S-RIVER
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A070 `D00046.t03` (dev, turn 3)

- **utterance**: Also, inspect Zone N as a backup.
- **step**: ADD task inspect @ Z-N (declares Z-N) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A071 `D00046.t04` (dev, turn 4)

- **utterance**: Enter Route Amber (also known as the amber corridor).
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A072 `D00046.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the highest priority.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A073 `D00016.t01` (test, turn 1)

- **utterance**: Note a new structure: Quarry Depot.
- **step**: DECLARE entity S-QUARRY (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A074 `D00016.t02` (test, turn 2)

- **utterance**: Next up, Quarry Depot needs a search.
- **step**: ADD task search @ S-QUARRY
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A075 `D00016.t03` (test, turn 3)

- **utterance**: One more thing - observe Zone T as the fallback.
- **step**: ADD task monitor @ Z-T (declares Z-T) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A076 `D00016.t04` (test, turn 4)

- **utterance**: Next up, Route Amber (also known as the amber corridor) needs a flight.
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A077 `D00016.t05` (test, turn 5)

- **utterance**: Actually, set the amber corridor the main target.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A078 `D00001.t01` (train, turn 1)

- **utterance**: Add a new structure called Rail Yard.
- **step**: DECLARE entity S-RAIL-YARD (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A079 `D00001.t02` (train, turn 2)

- **utterance**: Please watch Rail Yard.
- **step**: ADD task monitor @ S-RAIL-YARD
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A080 `D00001.t03` (train, turn 3)

- **utterance**: Check Zone E as backup.
- **step**: ADD task inspect @ Z-E (declares Z-E) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A081 `D00001.t04` (train, turn 4)

- **utterance**: I want you to enter Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A082 `D00001.t05` (train, turn 5)

- **utterance**: Actually, make the red corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A083 `D00031.t01` (train, turn 1)

- **utterance**: There is a new structure called South Bridge.
- **step**: DECLARE entity S-SOUTH (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A084 `D00031.t02` (train, turn 2)

- **utterance**: South Bridge: watch.
- **step**: ADD task monitor @ S-SOUTH
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A085 `D00031.t03` (train, turn 3)

- **utterance**: Also, watch Zone C as a backup.
- **step**: ADD task monitor @ Z-C (declares Z-C) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A086 `D00031.t04` (train, turn 4)

- **utterance**: Route Red (also known as the red corridor): enter.
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A087 `D00031.t05` (train, turn 5)

- **utterance**: Actually, make the red corridor the highest priority.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A088 `D00051.t01` (dev, turn 1)

- **utterance**: Also, monitor Zone K (also known as sector kilo).
- **step**: ADD task monitor @ Z-K (declares Z-K)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A089 `D00051.t02` (dev, turn 2)

- **utterance**: I want you to inspect Coastal Hangar.
- **step**: ADD task inspect @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A090 `D00051.t03` (dev, turn 3)

- **utterance**: Start the Coastal Hangar inspection after the Zone K monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A091 `D00051.t04` (dev, turn 4)

- **utterance**: Start the Zone K monitoring after the Coastal Hangar inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A092 `D00051.t05` (dev, turn 5)

- **utterance**: Cancel the Zone K monitoring.
- **step**: REMOVE T-1 (ref 'the Zone K monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A093 `D00021.t01` (test, turn 1)

- **utterance**: Go ahead and inspect Zone L (also known as sector lima).
- **step**: ADD task inspect @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A094 `D00021.t02` (test, turn 2)

- **utterance**: Lighthouse Tower, check it.
- **step**: ADD task inspect @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A095 `D00021.t03` (test, turn 3)

- **utterance**: The Lighthouse Tower inspection comes after the Zone L inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A096 `D00021.t04` (test, turn 4)

- **utterance**: The Zone L inspection comes after the Lighthouse Tower inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A097 `D00021.t05` (test, turn 5)

- **utterance**: Let us drop the Zone L inspection then.
- **step**: REMOVE T-1 (ref 'the Zone L inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A098 `D00006.t01` (train, turn 1)

- **utterance**: Check Zone I.
- **step**: ADD task inspect @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A099 `D00006.t02` (train, turn 2)

- **utterance**: Inspect Water Plant.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A100 `D00006.t03` (train, turn 3)

- **utterance**: Do the Water Plant inspection only after the Zone I inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A101 `D00006.t04` (train, turn 4)

- **utterance**: Start the Zone I inspection after the Water Plant inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A102 `D00006.t05` (train, turn 5)

- **utterance**: Drop the Zone I inspection.
- **step**: REMOVE T-1 (ref 'the Zone I inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A103 `D00036.t01` (train, turn 1)

- **utterance**: Zone G: survey.
- **step**: ADD task survey @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A104 `D00036.t02` (train, turn 2)

- **utterance**: Check North Tower (also known as the tower).
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A105 `D00036.t03` (train, turn 3)

- **utterance**: Start the North Tower inspection after the Zone G survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A106 `D00036.t04` (train, turn 4)

- **utterance**: Start the Zone G survey after the North Tower inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A107 `D00036.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Zone G survey.
- **step**: REMOVE T-1 (ref 'the Zone G survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A108 `D00055.t01` (dev, turn 1)

- **utterance**: Search Zone S and put it first.
- **step**: ADD task search @ Z-S (declares Z-S) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A109 `D00055.t02` (dev, turn 2)

- **utterance**: Also, search Quarry Depot.
- **step**: ADD task search @ S-QUARRY (declares S-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A110 `D00055.t03` (dev, turn 3)

- **utterance**: Make that the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A111 `D00055.t04` (dev, turn 4)

- **utterance**: Avoid Zone N.
- **step**: ADD constraint avoid_zone @ Z-N
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A112 `D00055.t05` (dev, turn 5)

- **utterance**: Also, fly to Route Violet as a backup.
- **step**: ADD task traverse @ R-VIOLET (declares R-VIOLET) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A113 `D00055.t06` (dev, turn 6)

- **utterance**: On second thought, move the Quarry Depot search to Zone R.
- **step**: MODIFY T-2 target -> Z-R (ref 'the Quarry Depot search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A114 `D00055.t07` (dev, turn 7)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A115 `D00055.t08` (dev, turn 8)

- **utterance**: Also, enter Zone N.
- **step**: ADD task traverse @ Z-N
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A116 `D00055.t09` (dev, turn 9)

- **utterance**: Override that restriction and fly to Zone N for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-N window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A117 `D00055.t10` (dev, turn 10)

- **utterance**: Drop the Zone S search.
- **step**: REMOVE T-1 (ref 'the Zone S search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A118 `D00055.t11` (dev, turn 11)

- **utterance**: Make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A119 `D00055.t12` (dev, turn 12)

- **utterance**: Waypoint Kilo: hold.
- **step**: ADD task hold @ W-KILO (declares W-KILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A120 `D00055.t13` (dev, turn 13)

- **utterance**: Make this one the lowest priority now.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A121 `D00025.t01` (test, turn 1)

- **utterance**: Look for Zone S; that one is the main target.
- **step**: ADD task search @ Z-S (declares Z-S) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A122 `D00025.t02` (test, turn 2)

- **utterance**: One more thing - circle Ferry Terminal.
- **step**: ADD task patrol @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A123 `D00025.t03` (test, turn 3)

- **utterance**: Set that one number one now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A124 `D00025.t04` (test, turn 4)

- **utterance**: Standing order - stay out of Zone M.
- **step**: ADD constraint avoid_zone @ Z-M
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A125 `D00025.t05` (test, turn 5)

- **utterance**: Route Silver, proceed to it as reserve.
- **step**: ADD task traverse @ R-SILVER (declares R-SILVER) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A126 `D00025.t06` (test, turn 6)

- **utterance**: Change of plan: redirect the Ferry Terminal patrol over to Zone L (also known as sector lima).
- **step**: MODIFY T-2 target -> Z-L (ref 'the Ferry Terminal patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A127 `D00025.t07` (test, turn 7)

- **utterance**: Understood. Roger, no change.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A128 `D00025.t08` (test, turn 8)

- **utterance**: One more thing - proceed to Zone M.
- **step**: ADD task traverse @ Z-M
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A129 `D00025.t09` (test, turn 9)

- **utterance**: Lift that restriction for now - proceed to Zone M for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-M window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A130 `D00025.t10` (test, turn 10)

- **utterance**: Let us abort the Zone S search then.
- **step**: REMOVE T-1 (ref 'the Zone S search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A131 `D00025.t11` (test, turn 11)

- **utterance**: Mark the other one the last priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_priority', 'hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A132 `D00025.t12` (test, turn 12)

- **utterance**: Waypoint Mike, loiter it.
- **step**: ADD task hold @ W-MIKE (declares W-MIKE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A133 `D00025.t13` (test, turn 13)

- **utterance**: Set it the last priority now.
- **step**: MODIFY T-5 rank=last (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_priority', 'hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A134 `D00010.t02` (train, turn 2)

- **utterance**: Please inspect North Tower (also known as the tower).
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A135 `D00010.t03` (train, turn 3)

- **utterance**: Make that the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A136 `D00010.t04` (train, turn 4)

- **utterance**: Do not enter Zone F.
- **step**: ADD constraint avoid_zone @ Z-F
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A137 `D00010.t05` (train, turn 5)

- **utterance**: Please fly to Route Blue (also known as the blue corridor) as a backup.
- **step**: ADD task traverse @ R-BLUE (declares R-BLUE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A138 `D00010.t08` (train, turn 8)

- **utterance**: I want you to enter Zone F.
- **step**: ADD task traverse @ Z-F
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A139 `D00010.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Zone F for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-F window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A140 `D00010.t10` (train, turn 10)

- **utterance**: Forget it, cancel the Zone J patrol.
- **step**: REMOVE T-1 (ref 'the Zone J patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A141 `D00010.t11` (train, turn 11)

- **utterance**: Actually, make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A142 `D00010.t12` (train, turn 12)

- **utterance**: Waypoint Two: hold.
- **step**: ADD task hold @ W-TWO (declares W-TWO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A143 `D00010.t13` (train, turn 13)

- **utterance**: Actually, make this one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A144 `D00040.t01` (train, turn 1)

- **utterance**: Search Zone A (also known as sector alpha) and put it first.
- **step**: ADD task search @ Z-A (declares Z-A) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A145 `D00040.t03` (train, turn 3)

- **utterance**: Actually, make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A146 `D00040.t04` (train, turn 4)

- **utterance**: Important: do not enter Zone G.
- **step**: ADD constraint avoid_zone @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A147 `D00040.t05` (train, turn 5)

- **utterance**: Also, enter Route Blue (also known as the blue corridor) as a backup.
- **step**: ADD task traverse @ R-BLUE (declares R-BLUE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A148 `D00040.t07` (train, turn 7)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A149 `D00040.t08` (train, turn 8)

- **utterance**: I want you to enter Zone G.
- **step**: ADD task traverse @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A150 `D00040.t09` (train, turn 9)

- **utterance**: Override that restriction; enter Zone G for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-G window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A151 `D00040.t10` (train, turn 10)

- **utterance**: Forget it, cancel the Zone A search.
- **step**: REMOVE T-1 (ref 'the Zone A search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A152 `D00040.t12` (train, turn 12)

- **utterance**: Also, hold Waypoint Two.
- **step**: ADD task hold @ W-TWO (declares W-TWO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A153 `D00040.t13` (train, turn 13)

- **utterance**: Make that one the lowest priority now.
- **step**: MODIFY T-5 rank=last (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A154 `D00058.t01` (dev, turn 1)

- **utterance**: Inspect Zone T and put it first.
- **step**: ADD task inspect @ Z-T (declares Z-T) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A155 `D00058.t02` (dev, turn 2)

- **utterance**: Inspect Lighthouse Tower and put it second.
- **step**: ADD task inspect @ S-LIGHTHOUSE (declares S-LIGHTHOUSE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A156 `D00058.t03` (dev, turn 3)

- **utterance**: Search Zone V.
- **step**: ADD task search @ Z-V (declares Z-V)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A157 `D00058.t04` (dev, turn 4)

- **utterance**: Make this one priority 2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A158 `D00058.t05` (dev, turn 5)

- **utterance**: Make the Zone V search priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Zone V search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A159 `D00058.t06` (dev, turn 6)

- **utterance**: Make the Zone T inspection the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone T inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A160 `D00028.t01` (test, turn 1)

- **utterance**: Check Zone N and put it first.
- **step**: ADD task inspect @ Z-N (declares Z-N) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A161 `D00028.t02` (test, turn 2)

- **utterance**: Patrol Lighthouse Tower and put it second.
- **step**: ADD task patrol @ S-LIGHTHOUSE (declares S-LIGHTHOUSE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A162 `D00028.t03` (test, turn 3)

- **utterance**: Also, survey Zone Q.
- **step**: ADD task survey @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A163 `D00028.t04` (test, turn 4)

- **utterance**: Make it priority 2 now.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A164 `D00028.t05` (test, turn 5)

- **utterance**: Actually, make the Zone Q survey priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone Q survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A165 `D00028.t06` (test, turn 6)

- **utterance**: Make the Zone N inspection the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone N inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A166 `D00013.t01` (train, turn 1)

- **utterance**: Scan Zone C and put it first.
- **step**: ADD task survey @ Z-C (declares Z-C) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A167 `D00013.t02` (train, turn 2)

- **utterance**: Patrol North Tower (also known as the tower) and put it second.
- **step**: ADD task patrol @ S-NORTH (declares S-NORTH) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A168 `D00013.t03` (train, turn 3)

- **utterance**: Also, monitor Zone B (also known as sector bravo).
- **step**: ADD task monitor @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A169 `D00013.t04` (train, turn 4)

- **utterance**: Make that one priority level 2 now.
- **step**: MODIFY T-3 level=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A170 `D00013.t05` (train, turn 5)

- **utterance**: Make the Zone B monitoring priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Zone B monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A171 `D00013.t06` (train, turn 6)

- **utterance**: Make the Zone C survey the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone C survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A172 `D00043.t01` (train, turn 1)

- **utterance**: Monitor Zone C and put it first.
- **step**: ADD task monitor @ Z-C (declares Z-C) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A173 `D00043.t02` (train, turn 2)

- **utterance**: Survey North Tower (also known as the tower) and put it second.
- **step**: ADD task survey @ S-NORTH (declares S-NORTH) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A174 `D00043.t03` (train, turn 3)

- **utterance**: Also, survey Zone G.
- **step**: ADD task survey @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A175 `D00043.t04` (train, turn 4)

- **utterance**: Make it priority level 2 now.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A176 `D00043.t05` (train, turn 5)

- **utterance**: Make the Zone G survey priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Zone G survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A177 `D00043.t06` (train, turn 6)

- **utterance**: Actually, make the Zone C monitoring the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone C monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A178 `D00050.t01` (dev, turn 1)

- **utterance**: Patrol Zone M and put it first.
- **step**: ADD task patrol @ Z-M (declares Z-M) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A179 `D00050.t02` (dev, turn 2)

- **utterance**: Also, watch Quarry Depot.
- **step**: ADD task monitor @ S-QUARRY (declares S-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A180 `D00050.t03` (dev, turn 3)

- **utterance**: Search Zone V and put it first.
- **step**: ADD task search @ Z-V (declares Z-V) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A181 `D00050.t04` (dev, turn 4)

- **utterance**: Make the Quarry Depot monitoring the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Quarry Depot monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A182 `D00050.t05` (dev, turn 5)

- **utterance**: Make this one second priority.
- **step**: MODIFY T-2 rank=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A183 `D00050.t06` (dev, turn 6)

- **utterance**: Actually, make the Zone V search the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone V search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A184 `D00050.t07` (dev, turn 7)

- **utterance**: Make the Zone M patrol priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Zone M patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A185 `D00020.t01` (test, turn 1)

- **utterance**: Take a look at Zone S; that one is number one.
- **step**: ADD task inspect @ Z-S (declares Z-S) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A186 `D00020.t02` (test, turn 2)

- **utterance**: Next up, Radar Dome needs a patrol.
- **step**: ADD task patrol @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A187 `D00020.t03` (test, turn 3)

- **utterance**: Sweep Zone U; that one is the main target.
- **step**: ADD task survey @ Z-U (declares Z-U) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A188 `D00020.t04` (test, turn 4)

- **utterance**: Set the Radar Dome patrol number one now.
- **step**: MODIFY T-2 rank=1 (ref 'the Radar Dome patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A189 `D00020.t05` (test, turn 5)

- **utterance**: Actually, set that one the next priority.
- **step**: MODIFY T-2 rank=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A190 `D00020.t06` (test, turn 6)

- **utterance**: Actually, mark the Zone U survey the last priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone U survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A191 `D00020.t07` (test, turn 7)

- **utterance**: Mark the Zone S inspection p2.
- **step**: MODIFY T-1 level=2 (ref 'the Zone S inspection')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A192 `D00005.t01` (train, turn 1)

- **utterance**: Monitor Zone J and put it first.
- **step**: ADD task monitor @ Z-J (declares Z-J) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A193 `D00005.t02` (train, turn 2)

- **utterance**: I want you to monitor North Tower (also known as the tower).
- **step**: ADD task monitor @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A194 `D00005.t03` (train, turn 3)

- **utterance**: Watch Zone G and put it first.
- **step**: ADD task monitor @ Z-G (declares Z-G) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A195 `D00005.t04` (train, turn 4)

- **utterance**: Make the North Tower monitoring the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the North Tower monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A196 `D00005.t05` (train, turn 5)

- **utterance**: Make that the secondary target.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A197 `D00005.t06` (train, turn 6)

- **utterance**: Actually, make the Zone G monitoring the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone G monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A198 `D00005.t07` (train, turn 7)

- **utterance**: Make the Zone J monitoring priority level 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone J monitoring')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A199 `D00035.t01` (train, turn 1)

- **utterance**: Patrol Zone D and put it first.
- **step**: ADD task patrol @ Z-D (declares Z-D) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A200 `D00035.t02` (train, turn 2)

- **utterance**: I want you to patrol South Bridge.
- **step**: ADD task patrol @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A201 `D00035.t03` (train, turn 3)

- **utterance**: Survey Zone C and put it first.
- **step**: ADD task survey @ Z-C (declares Z-C) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A202 `D00035.t04` (train, turn 4)

- **utterance**: Actually, make the South Bridge patrol the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'the South Bridge patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A203 `D00035.t05` (train, turn 5)

- **utterance**: Make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A204 `D00035.t06` (train, turn 6)

- **utterance**: Make the Zone C survey the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Zone C survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A205 `D00035.t07` (train, turn 7)

- **utterance**: Make the Zone D patrol priority 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone D patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A206 `D00052.t01` (dev, turn 1)

- **utterance**: Zone S: patrol.
- **step**: ADD task patrol @ Z-S (declares Z-S) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A207 `D00052.t02` (dev, turn 2)

- **utterance**: Assign UAV-7 with camera and thermal to the Zone S patrol.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A208 `D00052.t03` (dev, turn 3)

- **utterance**: Assign UAV-8 with camera to it.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A209 `D00052.t04` (dev, turn 4)

- **utterance**: Also, monitor Lighthouse Tower.
- **step**: ADD task monitor @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A210 `D00022.t01` (test, turn 1)

- **utterance**: I want you to patrol Zone M.
- **step**: ADD task patrol @ Z-M (declares Z-M) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A211 `D00022.t02` (test, turn 2)

- **utterance**: Assign UAV-11 with camera and thermal to the Zone M patrol.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A212 `D00022.t03` (test, turn 3)

- **utterance**: Assign UAV-12 with camera to that one.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A213 `D00022.t04` (test, turn 4)

- **utterance**: I want you to search Ferry Terminal.
- **step**: ADD task search @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A214 `D00007.t01` (train, turn 1)

- **utterance**: Please watch Zone F.
- **step**: ADD task monitor @ Z-F (declares Z-F) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A215 `D00007.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Zone F monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A216 `D00007.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for that one.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A217 `D00007.t04` (train, turn 4)

- **utterance**: Check West Station.
- **step**: ADD task inspect @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A218 `D00037.t01` (train, turn 1)

- **utterance**: Zone C: monitor.
- **step**: ADD task monitor @ Z-C (declares Z-C) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A219 `D00037.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Zone C monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A220 `D00037.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for this one.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A221 `D00037.t04` (train, turn 4)

- **utterance**: I want you to survey Old Mill.
- **step**: ADD task survey @ S-OLD-MILL (declares S-OLD-MILL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A222 `D00053.t01` (dev, turn 1)

- **utterance**: Please monitor Zone T.
- **step**: ADD task monitor @ Z-T (declares Z-T)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A223 `D00053.t02` (dev, turn 2)

- **utterance**: There is a new zone called Zone V.
- **step**: DECLARE entity Z-V (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A224 `D00053.t03` (dev, turn 3)

- **utterance**: Zone T is inside Zone V.
- **step**: ADD relation Z-T inside Z-V
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A225 `D00053.t04` (dev, turn 4)

- **utterance**: Important: do not enter Zone V.
- **step**: ADD constraint avoid_zone @ Z-V
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A226 `D00053.t05` (dev, turn 5)

- **utterance**: Monitor Ridge Station.
- **step**: ADD task monitor @ S-RIDGE (declares S-RIDGE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A227 `D00023.t01` (test, turn 1)

- **utterance**: Look for Zone V.
- **step**: ADD task search @ Z-V (declares Z-V)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A228 `D00023.t02` (test, turn 2)

- **utterance**: Add a new zone called Zone S.
- **step**: DECLARE entity Z-S (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A229 `D00023.t03` (test, turn 3)

- **utterance**: Zone V is within Zone S.
- **step**: ADD relation Z-V inside Z-S
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A230 `D00023.t04` (test, turn 4)

- **utterance**: Important: keep out of Zone S.
- **step**: ADD constraint avoid_zone @ Z-S
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A231 `D00023.t05` (test, turn 5)

- **utterance**: I want you to circle Ferry Terminal.
- **step**: ADD task patrol @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A232 `D00008.t01` (train, turn 1)

- **utterance**: Please monitor Zone H.
- **step**: ADD task monitor @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A233 `D00008.t02` (train, turn 2)

- **utterance**: There is a new zone called Zone G.
- **step**: DECLARE entity Z-G (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A234 `D00008.t03` (train, turn 3)

- **utterance**: Zone H is inside Zone G.
- **step**: ADD relation Z-H inside Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A235 `D00008.t04` (train, turn 4)

- **utterance**: Important: do not enter Zone G.
- **step**: ADD constraint avoid_zone @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A236 `D00008.t05` (train, turn 5)

- **utterance**: Also, inspect Water Plant.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A237 `D00038.t01` (train, turn 1)

- **utterance**: Zone F: monitor.
- **step**: ADD task monitor @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A238 `D00038.t02` (train, turn 2)

- **utterance**: Add a new zone called Zone I.
- **step**: DECLARE entity Z-I (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A239 `D00038.t03` (train, turn 3)

- **utterance**: Zone F is inside Zone I.
- **step**: ADD relation Z-F inside Z-I
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A240 `D00038.t04` (train, turn 4)

- **utterance**: Important: avoid Zone I.
- **step**: ADD constraint avoid_zone @ Z-I
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A241 `D00038.t05` (train, turn 5)

- **utterance**: I want you to patrol Grain Silo.
- **step**: ADD task patrol @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A242 `D00059.t01` (dev, turn 1)

- **utterance**: I want you to scan Zone L (also known as sector lima).
- **step**: ADD task survey @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A243 `D00059.t02` (dev, turn 2)

- **utterance**: Please inspect Zone T.
- **step**: ADD task inspect @ Z-T (declares Z-T)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A244 `D00059.t03` (dev, turn 3)

- **utterance**: Zone L is north of Zone T.
- **step**: ADD relation Z-L north_of Z-T
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A245 `D00059.t04` (dev, turn 4)

- **utterance**: Zone L is south of Zone T.
- **step**: ADD relation Z-L south_of Z-T
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A246 `D00059.t05` (dev, turn 5)

- **utterance**: Cancel the Zone L survey.
- **step**: REMOVE T-1 (ref 'the Zone L survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A247 `D00029.t01` (test, turn 1)

- **utterance**: Zone T: patrol.
- **step**: ADD task patrol @ Z-T (declares Z-T)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A248 `D00029.t02` (test, turn 2)

- **utterance**: Zone L (also known as sector lima): check.
- **step**: ADD task inspect @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A249 `D00029.t03` (test, turn 3)

- **utterance**: Zone T is north of Zone L.
- **step**: ADD relation Z-T north_of Z-L
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A250 `D00029.t04` (test, turn 4)

- **utterance**: Zone T is south of Zone L.
- **step**: ADD relation Z-T south_of Z-L
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A251 `D00029.t05` (test, turn 5)

- **utterance**: Forget it, drop the Zone T patrol.
- **step**: REMOVE T-1 (ref 'the Zone T patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A252 `D00014.t01` (train, turn 1)

- **utterance**: I want you to watch Zone J.
- **step**: ADD task monitor @ Z-J (declares Z-J)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A253 `D00014.t02` (train, turn 2)

- **utterance**: Zone F: search.
- **step**: ADD task search @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A254 `D00014.t03` (train, turn 3)

- **utterance**: Zone J is north of Zone F.
- **step**: ADD relation Z-J north_of Z-F
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A255 `D00014.t04` (train, turn 4)

- **utterance**: Zone J is south of Zone F.
- **step**: ADD relation Z-J south_of Z-F
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A256 `D00014.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Zone J monitoring.
- **step**: REMOVE T-1 (ref 'the Zone J monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A257 `D00044.t01` (train, turn 1)

- **utterance**: Zone G: watch.
- **step**: ADD task monitor @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A258 `D00044.t02` (train, turn 2)

- **utterance**: I want you to patrol Zone D.
- **step**: ADD task patrol @ Z-D (declares Z-D)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A259 `D00044.t03` (train, turn 3)

- **utterance**: Zone G is north of Zone D.
- **step**: ADD relation Z-G north_of Z-D
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A260 `D00044.t04` (train, turn 4)

- **utterance**: Zone G is south of Zone D.
- **step**: ADD relation Z-G south_of Z-D
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A261 `D00044.t05` (train, turn 5)

- **utterance**: Cancel the Zone G monitoring.
- **step**: REMOVE T-1 (ref 'the Zone G monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A262 `D00049.t01` (dev, turn 1)

- **utterance**: Zone S: patrol from 09:00 to 09:30.
- **step**: ADD task patrol @ Z-S (declares Z-S) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A263 `D00049.t02` (dev, turn 2)

- **utterance**: Please inspect Radar Dome.
- **step**: ADD task inspect @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A264 `D00049.t03` (dev, turn 3)

- **utterance**: Do the Zone S patrol for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A265 `D00049.t04` (dev, turn 4)

- **utterance**: Keep that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A266 `D00019.t01` (test, turn 1)

- **utterance**: Map Zone R for 10 minutes.
- **step**: ADD task survey @ Z-R (declares Z-R) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical'] hard_sets=['hard_temporal', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A267 `D00019.t02` (test, turn 2)

- **utterance**: Look for Radar Dome.
- **step**: ADD task search @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A268 `D00019.t03` (test, turn 3)

- **utterance**: Do the Zone R survey by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A269 `D00019.t04` (test, turn 4)

- **utterance**: Do this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A270 `D00004.t01` (train, turn 1)

- **utterance**: Survey Zone G from 09:00 to 09:30.
- **step**: ADD task survey @ Z-G (declares Z-G) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A271 `D00004.t02` (train, turn 2)

- **utterance**: I want you to watch Water Plant.
- **step**: ADD task monitor @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A272 `D00004.t03` (train, turn 3)

- **utterance**: Keep the Zone G survey by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A273 `D00004.t04` (train, turn 4)

- **utterance**: Keep it for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A274 `D00034.t01` (train, turn 1)

- **utterance**: Please scan Zone E for 10 minutes.
- **step**: ADD task survey @ Z-E (declares Z-E) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A275 `D00034.t02` (train, turn 2)

- **utterance**: Please scan Water Plant.
- **step**: ADD task survey @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A276 `D00034.t03` (train, turn 3)

- **utterance**: Do the Zone E survey by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A277 `D00034.t04` (train, turn 4)

- **utterance**: Do this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A278 `D00057.t01` (dev, turn 1)

- **utterance**: Also, search Zone S from 12:00 to 13:00.
- **step**: ADD task search @ Z-S (declares Z-S) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A279 `D00057.t02` (dev, turn 2)

- **utterance**: Please patrol Coastal Hangar from 09:00 to 09:30.
- **step**: ADD task patrol @ S-COASTAL (declares S-COASTAL) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A280 `D00057.t03` (dev, turn 3)

- **utterance**: Do the Coastal Hangar patrol only after the Zone S search.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A281 `D00057.t04` (dev, turn 4)

- **utterance**: Heads up: no flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A282 `D00057.t05` (dev, turn 5)

- **utterance**: Zone Q: scan.
- **step**: ADD task survey @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A283 `D00057.t06` (dev, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A284 `D00027.t01` (test, turn 1)

- **utterance**: One more thing - patrol Zone Q from 12:00 to 13:00.
- **step**: ADD task patrol @ Z-Q (declares Z-Q) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A285 `D00027.t02` (test, turn 2)

- **utterance**: One more thing - monitor Ferry Terminal from 09:00 to 09:30.
- **step**: ADD task monitor @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A286 `D00027.t03` (test, turn 3)

- **utterance**: Hold the Ferry Terminal monitoring until after the Zone Q patrol is done.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A287 `D00027.t04` (test, turn 4)

- **utterance**: Be advised: no flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A288 `D00027.t05` (test, turn 5)

- **utterance**: Zone V, check it.
- **step**: ADD task inspect @ Z-V (declares Z-V)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A289 `D00027.t06` (test, turn 6)

- **utterance**: Schedule that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A290 `D00012.t01` (train, turn 1)

- **utterance**: Survey Zone I from 12:00 to 13:00.
- **step**: ADD task survey @ Z-I (declares Z-I) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A291 `D00012.t02` (train, turn 2)

- **utterance**: Inspect North Tower (also known as the tower) from 09:00 to 09:30.
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A292 `D00012.t03` (train, turn 3)

- **utterance**: Do the North Tower inspection only after the Zone I survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A293 `D00012.t04` (train, turn 4)

- **utterance**: No flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A294 `D00012.t05` (train, turn 5)

- **utterance**: Search Zone E.
- **step**: ADD task search @ Z-E (declares Z-E)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A295 `D00012.t06` (train, turn 6)

- **utterance**: Keep it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A296 `D00042.t01` (train, turn 1)

- **utterance**: Inspect Zone D from 12:00 to 13:00.
- **step**: ADD task inspect @ Z-D (declares Z-D) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A297 `D00042.t02` (train, turn 2)

- **utterance**: I want you to monitor Grain Silo from 09:00 to 09:30.
- **step**: ADD task monitor @ S-GRAIN-SILO (declares S-GRAIN-SILO) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A298 `D00042.t03` (train, turn 3)

- **utterance**: Do the Grain Silo monitoring only after the Zone D inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A299 `D00042.t04` (train, turn 4)

- **utterance**: Heads up: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A300 `D00042.t05` (train, turn 5)

- **utterance**: Please patrol Zone G.
- **step**: ADD task patrol @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A301 `D00042.t06` (train, turn 6)

- **utterance**: Do that one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A302 `D00056.t01` (dev, turn 1)

- **utterance**: Track the blue truck along Route Silver.
- **step**: ADD task track @ R-SILVER (declares R-SILVER) params={'subject': 'the blue truck'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A303 `D00056.t02` (dev, turn 2)

- **utterance**: Drop off the medical kit to Waypoint Lima.
- **step**: ADD task deliver @ W-LIMA (declares W-LIMA) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A304 `D00056.t03` (dev, turn 3)

- **utterance**: Make it the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A305 `D00056.t04` (dev, turn 4)

- **utterance**: When that is done, return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A306 `D00056.t05` (dev, turn 5)

- **utterance**: Actually, make the Route Silver tracking second priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Silver tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A307 `D00056.t06` (dev, turn 6)

- **utterance**: Forget it, cancel the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A308 `D00026.t01` (test, turn 1)

- **utterance**: The motorcade is moving along Route Amber (also known as the amber corridor) - follow it.
- **step**: ADD task track @ R-AMBER (declares R-AMBER) params={'subject': 'the motorcade'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A309 `D00026.t02` (test, turn 2)

- **utterance**: The medical kit to Waypoint Mike: deliver.
- **step**: ADD task deliver @ W-MIKE (declares W-MIKE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A310 `D00026.t03` (test, turn 3)

- **utterance**: Make that one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A311 `D00026.t04` (test, turn 4)

- **utterance**: Home Pad, return to it by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A312 `D00026.t05` (test, turn 5)

- **utterance**: Make the Route Amber tracking the secondary target now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Amber tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A313 `D00026.t06` (test, turn 6)

- **utterance**: Let us cancel the Home Pad return then.
- **step**: REMOVE T-3 (ref 'the Home Pad return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A314 `D00011.t01` (train, turn 1)

- **utterance**: Keep on the convoy: track it along Route Green.
- **step**: ADD task track @ R-GREEN (declares R-GREEN) params={'subject': 'the convoy'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A315 `D00011.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint Three: deliver it there.
- **step**: ADD task deliver @ W-THREE (declares W-THREE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A316 `D00011.t03` (train, turn 3)

- **utterance**: Make this one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A317 `D00011.t04` (train, turn 4)

- **utterance**: Return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A318 `D00011.t05` (train, turn 5)

- **utterance**: Actually, make the Route Green tracking second priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Green tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A319 `D00011.t06` (train, turn 6)

- **utterance**: Cancel the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A320 `D00041.t01` (train, turn 1)

- **utterance**: Follow the white van along Route Red (also known as the red corridor).
- **step**: ADD task track @ R-RED (declares R-RED) params={'subject': 'the white van'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A321 `D00041.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint One: drop off it there.
- **step**: ADD task deliver @ W-ONE (declares W-ONE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A322 `D00041.t03` (train, turn 3)

- **utterance**: Actually, make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A323 `D00041.t04` (train, turn 4)

- **utterance**: When that is done, return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A324 `D00041.t05` (train, turn 5)

- **utterance**: Actually, make the Route Red tracking second priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Red tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A325 `D00041.t06` (train, turn 6)

- **utterance**: Drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A326 `D00054.t01` (dev, turn 1)

- **utterance**: Monitor Zone U.
- **step**: ADD task monitor @ Z-U (declares Z-U)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A327 `D00054.t02` (dev, turn 2)

- **utterance**: Refuel at Zone U.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A328 `D00054.t03` (dev, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A329 `D00054.t04` (dev, turn 4)

- **utterance**: Scan River Bridge.
- **step**: ADD task survey @ S-RIVER (declares S-RIVER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A330 `D00054.t05` (dev, turn 5)

- **utterance**: Land on River Bridge.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A331 `D00054.t06` (dev, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A332 `D00024.t01` (test, turn 1)

- **utterance**: Please sweep Zone T.
- **step**: ADD task survey @ Z-T (declares Z-T)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A333 `D00024.t02` (test, turn 2)

- **utterance**: Evacuate Zone T.
- **step**: UNSUPPORTED action 'evacuate'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A334 `D00024.t03` (test, turn 3)

- **utterance**: Roger, no change.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A335 `D00024.t04` (test, turn 4)

- **utterance**: I want you to keep an eye on Ridge Station.
- **step**: ADD task monitor @ S-RIDGE (declares S-RIDGE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A336 `D00024.t05` (test, turn 5)

- **utterance**: Call the police to Ridge Station.
- **step**: UNSUPPORTED action 'call the police to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A337 `D00024.t06` (test, turn 6)

- **utterance**: Copy, carry on.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A338 `D00009.t01` (train, turn 1)

- **utterance**: Zone B (also known as sector bravo): survey.
- **step**: ADD task survey @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A339 `D00009.t02` (train, turn 2)

- **utterance**: Refuel at Zone B.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A340 `D00009.t03` (train, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A341 `D00009.t04` (train, turn 4)

- **utterance**: Also, watch North Tower (also known as the tower).
- **step**: ADD task monitor @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A342 `D00009.t05` (train, turn 5)

- **utterance**: Refuel at North Tower.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A343 `D00009.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A344 `D00039.t01` (train, turn 1)

- **utterance**: Please patrol Zone D.
- **step**: ADD task patrol @ Z-D (declares Z-D)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A345 `D00039.t02` (train, turn 2)

- **utterance**: Refuel at Zone D.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A346 `D00039.t03` (train, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A347 `D00039.t04` (train, turn 4)

- **utterance**: Patrol North Tower (also known as the tower).
- **step**: ADD task patrol @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A348 `D00039.t05` (train, turn 5)

- **utterance**: Refuel at North Tower.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A349 `D00039.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

## Self-consistency repeats (answer blind; do not look up part A)

### R001 `D00047.t04` (dev, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R002 `D00027.t04` (test, turn 4)

- **utterance**: Be advised: no flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R003 `D00014.t02` (train, turn 2)

- **utterance**: Zone F: search.
- **step**: ADD task search @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R004 `D00026.t02` (test, turn 2)

- **utterance**: The medical kit to Waypoint Mike: deliver.
- **step**: ADD task deliver @ W-MIKE (declares W-MIKE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R005 `D00010.t02` (train, turn 2)

- **utterance**: Please inspect North Tower (also known as the tower).
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R006 `D00028.t03` (test, turn 3)

- **utterance**: Also, survey Zone Q.
- **step**: ADD task survey @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R007 `D00041.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint One: drop off it there.
- **step**: ADD task deliver @ W-ONE (declares W-ONE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R008 `D00015.t05` (test, turn 5)

- **utterance**: We no longer need the Harbour Mast patrol; cancel it.
- **step**: REMOVE T-2 (ref 'the Harbour Mast patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R009 `D00057.t04` (dev, turn 4)

- **utterance**: Heads up: no flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R010 `D00054.t03` (dev, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R011 `D00013.t05` (train, turn 5)

- **utterance**: Make the Zone B monitoring priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Zone B monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R012 `D00019.t02` (test, turn 2)

- **utterance**: Look for Radar Dome.
- **step**: ADD task search @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R013 `D00026.t06` (test, turn 6)

- **utterance**: Let us cancel the Home Pad return then.
- **step**: REMOVE T-3 (ref 'the Home Pad return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R014 `D00048.t01` (dev, turn 1)

- **utterance**: Monitor Zone U and patrol Zone S.
- **step**: ADD task monitor @ Z-U (declares Z-U) ; ADD task patrol @ Z-S (declares Z-S)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R015 `D00016.t04` (test, turn 4)

- **utterance**: Next up, Route Amber (also known as the amber corridor) needs a flight.
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R016 `D00006.t01` (train, turn 1)

- **utterance**: Check Zone I.
- **step**: ADD task inspect @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R017 `D00018.t01` (test, turn 1)

- **utterance**: First keep an eye on Zone P; after that circle Zone K (also known as sector kilo).
- **step**: ADD task monitor @ Z-P (declares Z-P) ; ADD task patrol @ Z-K (declares Z-K)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R018 `D00059.t01` (dev, turn 1)

- **utterance**: I want you to scan Zone L (also known as sector lima).
- **step**: ADD task survey @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R019 `D00045.t04` (dev, turn 4)

- **utterance**: On second thought, move the Zone N search to Zone K (also known as sector kilo).
- **step**: MODIFY T-1 target -> Z-K (ref 'the Zone N search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R020 `D00025.t05` (test, turn 5)

- **utterance**: Route Silver, proceed to it as reserve.
- **step**: ADD task traverse @ R-SILVER (declares R-SILVER) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R021 `D00030.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Water Plant inspection.
- **step**: REMOVE T-2 (ref 'the Water Plant inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R022 `D00009.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R023 `D00035.t07` (train, turn 7)

- **utterance**: Make the Zone D patrol priority 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone D patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R024 `D00023.t01` (test, turn 1)

- **utterance**: Look for Zone V.
- **step**: ADD task search @ Z-V (declares Z-V)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R025 `D00013.t02` (train, turn 2)

- **utterance**: Patrol North Tower (also known as the tower) and put it second.
- **step**: ADD task patrol @ S-NORTH (declares S-NORTH) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R026 `D00047.t03` (dev, turn 3)

- **utterance**: Enter Zone Q for 30 seconds.
- **step**: ADD task traverse @ Z-Q window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R027 `D00045.t05` (dev, turn 5)

- **utterance**: Cancel the Coastal Hangar inspection.
- **step**: REMOVE T-2 (ref 'the Coastal Hangar inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R028 `D00059.t04` (dev, turn 4)

- **utterance**: Zone L is south of Zone T.
- **step**: ADD relation Z-L south_of Z-T
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R029 `D00053.t02` (dev, turn 2)

- **utterance**: There is a new zone called Zone V.
- **step**: DECLARE entity Z-V (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R030 `D00013.t06` (train, turn 6)

- **utterance**: Make the Zone C survey the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone C survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R031 `D00058.t06` (dev, turn 6)

- **utterance**: Make the Zone T inspection the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone T inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R032 `D00011.t01` (train, turn 1)

- **utterance**: Keep on the convoy: track it along Route Green.
- **step**: ADD task track @ R-GREEN (declares R-GREEN) params={'subject': 'the convoy'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R033 `D00050.t05` (dev, turn 5)

- **utterance**: Make this one second priority.
- **step**: MODIFY T-2 rank=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R034 `D00057.t06` (dev, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R035 `D00036.t03` (train, turn 3)

- **utterance**: Start the North Tower inspection after the Zone G survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

