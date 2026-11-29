# Human audit sheet

- seed: 0; per (family, split) cell: 20; items: 370; self-consistency repeats: 37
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
- constraint_conflict_override / dev: 4
- constraint_conflict_override / test: 4
- constraint_conflict_override / train: 8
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
- task_duplication / dev: 6
- task_duplication / test: 6
- task_duplication / train: 12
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

### A001 `D00051.t01` (dev, turn 1)

- **utterance**: Monitor Zone K (also known as sector kilo) and patrol Zone R.
- **step**: ADD task monitor @ Z-K (declares Z-K) ; ADD task patrol @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A002 `D00051.t02` (dev, turn 2)

- **utterance**: Move that one to Zone T.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A003 `D00051.t03` (dev, turn 3)

- **utterance**: The Zone K monitoring.
- **step**: ANSWER 'the Zone K monitoring' -> MODIFY T-1 target -> Z-T (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A004 `D00051.t04` (dev, turn 4)

- **utterance**: Make the other one the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A005 `D00051.t05` (dev, turn 5)

- **utterance**: Survey Quarry Depot, then check River Bridge.
- **step**: ADD task survey @ S-QUARRY (declares S-QUARRY) ; ADD task inspect @ S-RIVER (declares S-RIVER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A006 `D00051.t06` (dev, turn 6)

- **utterance**: On second thought, move that one to Zone L (also known as sector lima).
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A007 `D00051.t07` (dev, turn 7)

- **utterance**: Quarry Depot.
- **step**: ANSWER 'Quarry Depot' -> MODIFY T-3 target -> Z-L (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A008 `D00019.t01` (test, turn 1)

- **utterance**: Examine Zone V, then circle Zone P.
- **step**: ADD task inspect @ Z-V (declares Z-V) ; ADD task patrol @ Z-P (declares Z-P)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound', 'ood_lexical'] hard_sets=['hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A009 `D00019.t02` (test, turn 2)

- **utterance**: Relocate that one to Zone K (also known as sector kilo).
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_lexical'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A010 `D00019.t03` (test, turn 3)

- **utterance**: The last one.
- **step**: ANSWER 'the last one' -> MODIFY T-2 target -> Z-K (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A011 `D00019.t04` (test, turn 4)

- **utterance**: Set the other one number one now.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A012 `D00019.t05` (test, turn 5)

- **utterance**: Circle Ridge Station and examine Radar Dome.
- **step**: ADD task patrol @ S-RIDGE (declares S-RIDGE) ; ADD task inspect @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound', 'ood_lexical'] hard_sets=['hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A013 `D00019.t06` (test, turn 6)

- **utterance**: On second thought, relocate that one to Zone M.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_lexical'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A014 `D00019.t07` (test, turn 7)

- **utterance**: Ridge Station.
- **step**: ANSWER 'Ridge Station' -> MODIFY T-3 target -> Z-M (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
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

### A022 `D00035.t01` (train, turn 1)

- **utterance**: Patrol Zone A (also known as sector alpha), then patrol Zone I.
- **step**: ADD task patrol @ Z-A (declares Z-A) ; ADD task patrol @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A023 `D00035.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Zone J.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A024 `D00035.t03` (train, turn 3)

- **utterance**: I mean Zone A.
- **step**: ANSWER 'Zone A' -> MODIFY T-1 target -> Z-J (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A025 `D00035.t04` (train, turn 4)

- **utterance**: Actually, make the other one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A026 `D00035.t05` (train, turn 5)

- **utterance**: Inspect North Tower (also known as the tower), then inspect West Station.
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH) ; ADD task inspect @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A027 `D00035.t06` (train, turn 6)

- **utterance**: On second thought, move that one to Zone E.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A028 `D00035.t07` (train, turn 7)

- **utterance**: I mean T-4.
- **step**: ANSWER 'T-4' -> MODIFY T-4 target -> Z-E (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A029 `D00048.t01` (dev, turn 1)

- **utterance**: Zone R: search.
- **step**: ADD task search @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A030 `D00048.t02` (dev, turn 2)

- **utterance**: Please search Lighthouse Tower.
- **step**: ADD task search @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A031 `D00048.t03` (dev, turn 3)

- **utterance**: Make this one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A032 `D00048.t04` (dev, turn 4)

- **utterance**: On second thought, move the Zone R search to Zone S.
- **step**: MODIFY T-1 target -> Z-S (ref 'the Zone R search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A033 `D00048.t05` (dev, turn 5)

- **utterance**: Forget it, drop the Lighthouse Tower search.
- **step**: REMOVE T-2 (ref 'the Lighthouse Tower search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A034 `D00016.t01` (test, turn 1)

- **utterance**: Next up, Zone P needs a search.
- **step**: ADD task search @ Z-P (declares Z-P)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A035 `D00016.t02` (test, turn 2)

- **utterance**: Next up, Lighthouse Tower needs a survey.
- **step**: ADD task survey @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A036 `D00016.t03` (test, turn 3)

- **utterance**: Mark that one the main target now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A037 `D00016.t04` (test, turn 4)

- **utterance**: Change of plan: relocate the Zone P search over to Zone K (also known as sector kilo).
- **step**: MODIFY T-1 target -> Z-K (ref 'the Zone P search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A038 `D00016.t05` (test, turn 5)

- **utterance**: We no longer need the Lighthouse Tower survey; scrap it.
- **step**: REMOVE T-2 (ref 'the Lighthouse Tower survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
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

### A044 `D00032.t01` (train, turn 1)

- **utterance**: Search Zone I.
- **step**: ADD task search @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A045 `D00032.t02` (train, turn 2)

- **utterance**: Please watch Water Plant.
- **step**: ADD task monitor @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A046 `D00032.t03` (train, turn 3)

- **utterance**: Make it the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A047 `D00032.t04` (train, turn 4)

- **utterance**: Move the Zone I search to Zone G.
- **step**: MODIFY T-1 target -> Z-G (ref 'the Zone I search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A048 `D00032.t05` (train, turn 5)

- **utterance**: Cancel the Water Plant monitoring.
- **step**: REMOVE T-2 (ref 'the Water Plant monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A049 `D00050.t01` (dev, turn 1)

- **utterance**: Please patrol Zone Q.
- **step**: ADD task patrol @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A050 `D00050.t02` (dev, turn 2)

- **utterance**: Important: avoid Zone T.
- **step**: ADD constraint avoid_zone @ Z-T
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A051 `D00050.t03` (dev, turn 3)

- **utterance**: Please fly to Zone T for 30 seconds.
- **step**: ADD task traverse @ Z-T window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A052 `D00050.t04` (dev, turn 4)

- **utterance**: Override that restriction; enter Zone T for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-T window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A053 `D00018.t01` (test, turn 1)

- **utterance**: Go ahead and keep an eye on Zone P.
- **step**: ADD task monitor @ Z-P (declares Z-P)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A054 `D00018.t02` (test, turn 2)

- **utterance**: Under no circumstances keep out of Zone K (also known as sector kilo).
- **step**: ADD constraint avoid_zone @ Z-K
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A055 `D00018.t03` (test, turn 3)

- **utterance**: Go ahead and proceed to Zone K for 30 seconds.
- **step**: ADD task traverse @ Z-K window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A056 `D00018.t04` (test, turn 4)

- **utterance**: Waive that restriction for now - head to Zone K for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-K window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A057 `D00002.t01` (train, turn 1)

- **utterance**: Check Zone H.
- **step**: ADD task inspect @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A058 `D00002.t02` (train, turn 2)

- **utterance**: Do not enter Zone C.
- **step**: ADD constraint avoid_zone @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A059 `D00002.t03` (train, turn 3)

- **utterance**: Please enter Zone C for 30 seconds.
- **step**: ADD task traverse @ Z-C window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A060 `D00002.t04` (train, turn 4)

- **utterance**: Override that restriction; enter Zone C for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-C window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A061 `D00034.t01` (train, turn 1)

- **utterance**: Also, check Zone C.
- **step**: ADD task inspect @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A062 `D00034.t02` (train, turn 2)

- **utterance**: Do not enter Zone E.
- **step**: ADD constraint avoid_zone @ Z-E
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A063 `D00034.t03` (train, turn 3)

- **utterance**: Fly to Zone E for 30 seconds.
- **step**: ADD task traverse @ Z-E window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A064 `D00034.t04` (train, turn 4)

- **utterance**: Override that restriction and fly to Zone E for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-E window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A065 `D00049.t01` (dev, turn 1)

- **utterance**: Add a new structure called Quarry Depot.
- **step**: DECLARE entity S-QUARRY (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A066 `D00049.t02` (dev, turn 2)

- **utterance**: Quarry Depot: watch.
- **step**: ADD task monitor @ S-QUARRY
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A067 `D00049.t03` (dev, turn 3)

- **utterance**: I want you to inspect Zone V as backup.
- **step**: ADD task inspect @ Z-V (declares Z-V) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A068 `D00049.t04` (dev, turn 4)

- **utterance**: Please fly to Route Amber (also known as the amber corridor).
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A069 `D00049.t05` (dev, turn 5)

- **utterance**: Actually, make the amber corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A070 `D00017.t01` (test, turn 1)

- **utterance**: Add a new structure called Coastal Hangar.
- **step**: DECLARE entity S-COASTAL (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A071 `D00017.t02` (test, turn 2)

- **utterance**: Sweep Coastal Hangar.
- **step**: ADD task survey @ S-COASTAL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A072 `D00017.t03` (test, turn 3)

- **utterance**: Also, sweep Zone Q as reserve.
- **step**: ADD task survey @ Z-Q (declares Z-Q) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A073 `D00017.t04` (test, turn 4)

- **utterance**: Route Amber (also known as the amber corridor): head to.
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A074 `D00017.t05` (test, turn 5)

- **utterance**: Actually, set the amber corridor the main target.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A075 `D00001.t01` (train, turn 1)

- **utterance**: Add a new structure called Rail Yard.
- **step**: DECLARE entity S-RAIL-YARD (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A076 `D00001.t02` (train, turn 2)

- **utterance**: Please watch Rail Yard.
- **step**: ADD task monitor @ S-RAIL-YARD
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A077 `D00001.t03` (train, turn 3)

- **utterance**: Check Zone E as backup.
- **step**: ADD task inspect @ Z-E (declares Z-E) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A078 `D00001.t04` (train, turn 4)

- **utterance**: I want you to enter Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A079 `D00001.t05` (train, turn 5)

- **utterance**: Actually, make the red corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A080 `D00033.t01` (train, turn 1)

- **utterance**: There is a new structure called Grain Silo.
- **step**: DECLARE entity S-GRAIN-SILO (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A081 `D00033.t02` (train, turn 2)

- **utterance**: Grain Silo: patrol.
- **step**: ADD task patrol @ S-GRAIN-SILO
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A082 `D00033.t03` (train, turn 3)

- **utterance**: Also, scan Zone F as a backup.
- **step**: ADD task survey @ Z-F (declares Z-F) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A083 `D00033.t04` (train, turn 4)

- **utterance**: Also, enter Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A084 `D00033.t05` (train, turn 5)

- **utterance**: Actually, make the red corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A085 `D00054.t01` (dev, turn 1)

- **utterance**: Monitor Zone U.
- **step**: ADD task monitor @ Z-U (declares Z-U)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A086 `D00054.t02` (dev, turn 2)

- **utterance**: Inspect Radar Dome.
- **step**: ADD task inspect @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A087 `D00054.t03` (dev, turn 3)

- **utterance**: Start the Radar Dome inspection after the Zone U monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A088 `D00054.t04` (dev, turn 4)

- **utterance**: Start the Zone U monitoring after the Radar Dome inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A089 `D00054.t05` (dev, turn 5)

- **utterance**: Drop the Zone U monitoring.
- **step**: REMOVE T-1 (ref 'the Zone U monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A090 `D00022.t01` (test, turn 1)

- **utterance**: I want you to patrol Zone M.
- **step**: ADD task patrol @ Z-M (declares Z-M)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A091 `D00022.t02` (test, turn 2)

- **utterance**: Please inspect Ferry Terminal.
- **step**: ADD task inspect @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A092 `D00022.t03` (test, turn 3)

- **utterance**: Do the Ferry Terminal inspection only after the Zone M patrol.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A093 `D00022.t04` (test, turn 4)

- **utterance**: Do the Zone M patrol only after the Ferry Terminal inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A094 `D00022.t05` (test, turn 5)

- **utterance**: Forget it, cancel the Zone M patrol.
- **step**: REMOVE T-1 (ref 'the Zone M patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A095 `D00006.t01` (train, turn 1)

- **utterance**: Check Zone I.
- **step**: ADD task inspect @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A096 `D00006.t02` (train, turn 2)

- **utterance**: Inspect Water Plant.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A097 `D00006.t03` (train, turn 3)

- **utterance**: Do the Water Plant inspection only after the Zone I inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A098 `D00006.t04` (train, turn 4)

- **utterance**: Start the Zone I inspection after the Water Plant inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A099 `D00006.t05` (train, turn 5)

- **utterance**: Drop the Zone I inspection.
- **step**: REMOVE T-1 (ref 'the Zone I inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A100 `D00038.t01` (train, turn 1)

- **utterance**: I want you to patrol Zone H.
- **step**: ADD task patrol @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A101 `D00038.t02` (train, turn 2)

- **utterance**: I want you to inspect East Depot.
- **step**: ADD task inspect @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A102 `D00038.t03` (train, turn 3)

- **utterance**: Do the East Depot inspection only after the Zone H patrol.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A103 `D00038.t04` (train, turn 4)

- **utterance**: Do the Zone H patrol only after the East Depot inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A104 `D00038.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Zone H patrol.
- **step**: REMOVE T-1 (ref 'the Zone H patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A105 `D00058.t01` (dev, turn 1)

- **utterance**: Inspect Zone T and put it first.
- **step**: ADD task inspect @ Z-T (declares Z-T) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A106 `D00058.t02` (dev, turn 2)

- **utterance**: I want you to inspect Ridge Station.
- **step**: ADD task inspect @ S-RIDGE (declares S-RIDGE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A107 `D00058.t03` (dev, turn 3)

- **utterance**: Make this one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A108 `D00058.t04` (dev, turn 4)

- **utterance**: Important: avoid Zone V.
- **step**: ADD constraint avoid_zone @ Z-V
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A109 `D00058.t05` (dev, turn 5)

- **utterance**: I want you to enter Route Amber (also known as the amber corridor) as backup.
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A110 `D00058.t06` (dev, turn 6)

- **utterance**: Move the Ridge Station inspection to Zone L (also known as sector lima).
- **step**: MODIFY T-2 target -> Z-L (ref 'the Ridge Station inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A111 `D00058.t07` (dev, turn 7)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A112 `D00058.t08` (dev, turn 8)

- **utterance**: I want you to fly to Zone V.
- **step**: ADD task traverse @ Z-V
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A113 `D00058.t09` (dev, turn 9)

- **utterance**: Override that restriction and enter Zone V for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-V window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A114 `D00058.t10` (dev, turn 10)

- **utterance**: Forget it, cancel the Zone T inspection.
- **step**: REMOVE T-1 (ref 'the Zone T inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A115 `D00058.t11` (dev, turn 11)

- **utterance**: Actually, make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A116 `D00058.t12` (dev, turn 12)

- **utterance**: Please hold Waypoint Mike.
- **step**: ADD task hold @ W-MIKE (declares W-MIKE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A117 `D00058.t13` (dev, turn 13)

- **utterance**: Make it the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A118 `D00026.t01` (test, turn 1)

- **utterance**: New task: scan Zone U, first.
- **step**: ADD task survey @ Z-U (declares Z-U) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A119 `D00026.t02` (test, turn 2)

- **utterance**: Next up, Ferry Terminal needs a patrol.
- **step**: ADD task patrol @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A120 `D00026.t03` (test, turn 3)

- **utterance**: Make it the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A121 `D00026.t04` (test, turn 4)

- **utterance**: Standing order - avoid Zone Q.
- **step**: ADD constraint avoid_zone @ Z-Q
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A122 `D00026.t05` (test, turn 5)

- **utterance**: Route Amber (also known as the amber corridor), enter it as a backup.
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A123 `D00026.t06` (test, turn 6)

- **utterance**: Change of plan: move the Ferry Terminal patrol over to Zone R.
- **step**: MODIFY T-2 target -> Z-R (ref 'the Ferry Terminal patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A124 `D00026.t07` (test, turn 7)

- **utterance**: Okay, keep the previous plan. Nothing else for now.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A125 `D00026.t08` (test, turn 8)

- **utterance**: One more thing - fly to Zone Q.
- **step**: ADD task traverse @ Z-Q
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A126 `D00026.t09` (test, turn 9)

- **utterance**: I am overriding that restriction: enter Zone Q for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-Q window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A127 `D00026.t10` (test, turn 10)

- **utterance**: Please drop the Zone U survey entirely.
- **step**: REMOVE T-1 (ref 'the Zone U survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A128 `D00026.t11` (test, turn 11)

- **utterance**: Make the other one the lowest priority now.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=['hard_priority', 'hard_long_context']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A129 `D00026.t12` (test, turn 12)

- **utterance**: One more thing - hover Waypoint Lima.
- **step**: ADD task hold @ W-LIMA (declares W-LIMA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A130 `D00026.t13` (test, turn 13)

- **utterance**: Actually, make this one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=['hard_priority', 'hard_long_context']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A131 `D00010.t02` (train, turn 2)

- **utterance**: Please inspect North Tower (also known as the tower).
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A132 `D00010.t03` (train, turn 3)

- **utterance**: Make that the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A133 `D00010.t04` (train, turn 4)

- **utterance**: Do not enter Zone F.
- **step**: ADD constraint avoid_zone @ Z-F
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A134 `D00010.t05` (train, turn 5)

- **utterance**: Please fly to Route Blue (also known as the blue corridor) as a backup.
- **step**: ADD task traverse @ R-BLUE (declares R-BLUE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A135 `D00010.t08` (train, turn 8)

- **utterance**: I want you to enter Zone F.
- **step**: ADD task traverse @ Z-F
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A136 `D00010.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Zone F for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-F window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A137 `D00010.t10` (train, turn 10)

- **utterance**: Forget it, cancel the Zone J patrol.
- **step**: REMOVE T-1 (ref 'the Zone J patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A138 `D00010.t11` (train, turn 11)

- **utterance**: Actually, make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A139 `D00010.t12` (train, turn 12)

- **utterance**: Waypoint Two: hold.
- **step**: ADD task hold @ W-TWO (declares W-TWO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A140 `D00010.t13` (train, turn 13)

- **utterance**: Actually, make this one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A141 `D00042.t01` (train, turn 1)

- **utterance**: Inspect Zone B (also known as sector bravo) and put it first.
- **step**: ADD task inspect @ Z-B (declares Z-B) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A142 `D00042.t03` (train, turn 3)

- **utterance**: Actually, make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A143 `D00042.t04` (train, turn 4)

- **utterance**: Important: avoid Zone G.
- **step**: ADD constraint avoid_zone @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A144 `D00042.t05` (train, turn 5)

- **utterance**: Please enter Route Red (also known as the red corridor) as a backup.
- **step**: ADD task traverse @ R-RED (declares R-RED) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A145 `D00042.t07` (train, turn 7)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A146 `D00042.t08` (train, turn 8)

- **utterance**: Also, enter Zone G.
- **step**: ADD task traverse @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A147 `D00042.t09` (train, turn 9)

- **utterance**: Override that restriction and fly to Zone G for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-G window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A148 `D00042.t10` (train, turn 10)

- **utterance**: Drop the Zone B inspection.
- **step**: REMOVE T-1 (ref 'the Zone B inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A149 `D00042.t12` (train, turn 12)

- **utterance**: Please hold Waypoint Three.
- **step**: ADD task hold @ W-THREE (declares W-THREE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A150 `D00042.t13` (train, turn 13)

- **utterance**: Make this one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A151 `D00061.t01` (dev, turn 1)

- **utterance**: Search Zone U and put it first.
- **step**: ADD task search @ Z-U (declares Z-U) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A152 `D00061.t02` (dev, turn 2)

- **utterance**: Survey Ferry Terminal and put it second.
- **step**: ADD task survey @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A153 `D00061.t03` (dev, turn 3)

- **utterance**: Please survey Zone S.
- **step**: ADD task survey @ Z-S (declares Z-S)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A154 `D00061.t04` (dev, turn 4)

- **utterance**: Actually, make it priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A155 `D00061.t05` (dev, turn 5)

- **utterance**: Make the Zone S survey priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone S survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A156 `D00061.t06` (dev, turn 6)

- **utterance**: Make the Zone U search the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone U search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A157 `D00029.t01` (test, turn 1)

- **utterance**: Search Zone Q and put it first.
- **step**: ADD task search @ Z-Q (declares Z-Q) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A158 `D00029.t02` (test, turn 2)

- **utterance**: Patrol Radar Dome and put it second.
- **step**: ADD task patrol @ S-RADAR-DOME (declares S-RADAR-DOME) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A159 `D00029.t03` (test, turn 3)

- **utterance**: Please scan Zone P.
- **step**: ADD task survey @ Z-P (declares Z-P)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A160 `D00029.t04` (test, turn 4)

- **utterance**: Make this one priority level 2 now.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A161 `D00029.t05` (test, turn 5)

- **utterance**: Make the Zone P survey priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Zone P survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A162 `D00029.t06` (test, turn 6)

- **utterance**: Make the Zone Q search the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone Q search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A163 `D00013.t01` (train, turn 1)

- **utterance**: Scan Zone C and put it first.
- **step**: ADD task survey @ Z-C (declares Z-C) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A164 `D00013.t02` (train, turn 2)

- **utterance**: Patrol North Tower (also known as the tower) and put it second.
- **step**: ADD task patrol @ S-NORTH (declares S-NORTH) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A165 `D00013.t03` (train, turn 3)

- **utterance**: Also, monitor Zone B (also known as sector bravo).
- **step**: ADD task monitor @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A166 `D00013.t04` (train, turn 4)

- **utterance**: Make that one priority level 2 now.
- **step**: MODIFY T-3 level=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A167 `D00013.t05` (train, turn 5)

- **utterance**: Make the Zone B monitoring priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Zone B monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A168 `D00013.t06` (train, turn 6)

- **utterance**: Make the Zone C survey the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone C survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A169 `D00045.t01` (train, turn 1)

- **utterance**: Survey Zone D and put it first.
- **step**: ADD task survey @ Z-D (declares Z-D) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A170 `D00045.t02` (train, turn 2)

- **utterance**: Inspect Water Plant and put it second.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A171 `D00045.t03` (train, turn 3)

- **utterance**: Scan Zone I.
- **step**: ADD task survey @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A172 `D00045.t04` (train, turn 4)

- **utterance**: Actually, make that one priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A173 `D00045.t05` (train, turn 5)

- **utterance**: Make the Zone I survey priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone I survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A174 `D00045.t06` (train, turn 6)

- **utterance**: Make the Zone D survey the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone D survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A175 `D00053.t01` (dev, turn 1)

- **utterance**: Search Zone R and put it first.
- **step**: ADD task search @ Z-R (declares Z-R) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A176 `D00053.t02` (dev, turn 2)

- **utterance**: I want you to patrol Quarry Depot.
- **step**: ADD task patrol @ S-QUARRY (declares S-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A177 `D00053.t03` (dev, turn 3)

- **utterance**: Search Zone P and put it first.
- **step**: ADD task search @ Z-P (declares Z-P) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A178 `D00053.t04` (dev, turn 4)

- **utterance**: Make the Quarry Depot patrol the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Quarry Depot patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A179 `D00053.t05` (dev, turn 5)

- **utterance**: Actually, make it second priority.
- **step**: MODIFY T-2 rank=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A180 `D00053.t06` (dev, turn 6)

- **utterance**: Make the Zone P search the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Zone P search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A181 `D00053.t07` (dev, turn 7)

- **utterance**: Make the Zone R search priority level 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone R search')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A182 `D00021.t01` (test, turn 1)

- **utterance**: Inspect Zone L (also known as sector lima); that one is the top priority.
- **step**: ADD task inspect @ Z-L (declares Z-L) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A183 `D00021.t02` (test, turn 2)

- **utterance**: Lighthouse Tower, survey it.
- **step**: ADD task survey @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A184 `D00021.t03` (test, turn 3)

- **utterance**: Check Zone N; that one is the highest priority.
- **step**: ADD task inspect @ Z-N (declares Z-N) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A185 `D00021.t04` (test, turn 4)

- **utterance**: Make the Lighthouse Tower survey the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the Lighthouse Tower survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A186 `D00021.t05` (test, turn 5)

- **utterance**: Actually, make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A187 `D00021.t06` (test, turn 6)

- **utterance**: Make the Zone N inspection the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Zone N inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A188 `D00021.t07` (test, turn 7)

- **utterance**: Make the Zone L inspection priority level 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone L inspection')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A189 `D00005.t01` (train, turn 1)

- **utterance**: Monitor Zone J and put it first.
- **step**: ADD task monitor @ Z-J (declares Z-J) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A190 `D00005.t02` (train, turn 2)

- **utterance**: I want you to monitor North Tower (also known as the tower).
- **step**: ADD task monitor @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A191 `D00005.t03` (train, turn 3)

- **utterance**: Watch Zone G and put it first.
- **step**: ADD task monitor @ Z-G (declares Z-G) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A192 `D00005.t04` (train, turn 4)

- **utterance**: Make the North Tower monitoring the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the North Tower monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A193 `D00005.t05` (train, turn 5)

- **utterance**: Make that the secondary target.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A194 `D00005.t06` (train, turn 6)

- **utterance**: Actually, make the Zone G monitoring the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone G monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A195 `D00005.t07` (train, turn 7)

- **utterance**: Make the Zone J monitoring priority level 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone J monitoring')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A196 `D00037.t01` (train, turn 1)

- **utterance**: Monitor Zone C and put it first.
- **step**: ADD task monitor @ Z-C (declares Z-C) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A197 `D00037.t02` (train, turn 2)

- **utterance**: Monitor Grain Silo.
- **step**: ADD task monitor @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A198 `D00037.t03` (train, turn 3)

- **utterance**: Patrol Zone I and put it first.
- **step**: ADD task patrol @ Z-I (declares Z-I) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A199 `D00037.t04` (train, turn 4)

- **utterance**: Make the Grain Silo monitoring the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Grain Silo monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A200 `D00037.t05` (train, turn 5)

- **utterance**: Actually, make that one the secondary target.
- **step**: MODIFY T-2 rank=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A201 `D00037.t06` (train, turn 6)

- **utterance**: Actually, make the Zone I patrol the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone I patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A202 `D00037.t07` (train, turn 7)

- **utterance**: Make the Zone C monitoring priority level 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone C monitoring')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A203 `D00055.t01` (dev, turn 1)

- **utterance**: I want you to search Zone T.
- **step**: ADD task search @ Z-T (declares Z-T) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A204 `D00055.t02` (dev, turn 2)

- **utterance**: Assign UAV-7 with camera and thermal to the Zone T search.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A205 `D00055.t03` (dev, turn 3)

- **utterance**: Use UAV-8 (camera) for that one.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A206 `D00055.t04` (dev, turn 4)

- **utterance**: Please check Harbour Mast (also known as the mast).
- **step**: ADD task inspect @ S-HARBOUR (declares S-HARBOUR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A207 `D00023.t01` (test, turn 1)

- **utterance**: Observe Zone T.
- **step**: ADD task monitor @ Z-T (declares Z-T) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A208 `D00023.t02` (test, turn 2)

- **utterance**: Assign UAV-11 with camera and thermal to the Zone T monitoring.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A209 `D00023.t03` (test, turn 3)

- **utterance**: Use UAV-12 (camera) for it.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A210 `D00023.t04` (test, turn 4)

- **utterance**: Keep an eye on Ferry Terminal.
- **step**: ADD task monitor @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A211 `D00007.t01` (train, turn 1)

- **utterance**: Please watch Zone F.
- **step**: ADD task monitor @ Z-F (declares Z-F) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A212 `D00007.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Zone F monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A213 `D00007.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for that one.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A214 `D00007.t04` (train, turn 4)

- **utterance**: Check West Station.
- **step**: ADD task inspect @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A215 `D00039.t01` (train, turn 1)

- **utterance**: Please patrol Zone D.
- **step**: ADD task patrol @ Z-D (declares Z-D) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A216 `D00039.t02` (train, turn 2)

- **utterance**: Assign UAV-1 with camera and thermal to the Zone D patrol.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A217 `D00039.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for it.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A218 `D00039.t04` (train, turn 4)

- **utterance**: Patrol North Tower (also known as the tower).
- **step**: ADD task patrol @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A219 `D00056.t01` (dev, turn 1)

- **utterance**: Zone R: survey.
- **step**: ADD task survey @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A220 `D00056.t02` (dev, turn 2)

- **utterance**: Add a new zone called Zone N.
- **step**: DECLARE entity Z-N (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A221 `D00056.t03` (dev, turn 3)

- **utterance**: Zone R is inside Zone N.
- **step**: ADD relation Z-R inside Z-N
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A222 `D00056.t04` (dev, turn 4)

- **utterance**: Avoid Zone N.
- **step**: ADD constraint avoid_zone @ Z-N
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A223 `D00056.t05` (dev, turn 5)

- **utterance**: I want you to survey Coastal Hangar.
- **step**: ADD task survey @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A224 `D00024.t01` (test, turn 1)

- **utterance**: Please look for Zone L (also known as sector lima).
- **step**: ADD task search @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A225 `D00024.t02` (test, turn 2)

- **utterance**: Add a new zone called Zone R.
- **step**: DECLARE entity Z-R (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A226 `D00024.t03` (test, turn 3)

- **utterance**: Zone L is within Zone R.
- **step**: ADD relation Z-L inside Z-R
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A227 `D00024.t04` (test, turn 4)

- **utterance**: Keep out of Zone R.
- **step**: ADD constraint avoid_zone @ Z-R
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A228 `D00024.t05` (test, turn 5)

- **utterance**: Observe Lighthouse Tower.
- **step**: ADD task monitor @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A229 `D00008.t01` (train, turn 1)

- **utterance**: Please monitor Zone H.
- **step**: ADD task monitor @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A230 `D00008.t02` (train, turn 2)

- **utterance**: There is a new zone called Zone G.
- **step**: DECLARE entity Z-G (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A231 `D00008.t03` (train, turn 3)

- **utterance**: Zone H is inside Zone G.
- **step**: ADD relation Z-H inside Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A232 `D00008.t04` (train, turn 4)

- **utterance**: Important: do not enter Zone G.
- **step**: ADD constraint avoid_zone @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A233 `D00008.t05` (train, turn 5)

- **utterance**: Also, inspect Water Plant.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A234 `D00040.t01` (train, turn 1)

- **utterance**: Please scan Zone J.
- **step**: ADD task survey @ Z-J (declares Z-J)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A235 `D00040.t02` (train, turn 2)

- **utterance**: There is a new zone called Zone H.
- **step**: DECLARE entity Z-H (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A236 `D00040.t03` (train, turn 3)

- **utterance**: Zone J is inside Zone H.
- **step**: ADD relation Z-J inside Z-H
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A237 `D00040.t04` (train, turn 4)

- **utterance**: Important: do not enter Zone H.
- **step**: ADD constraint avoid_zone @ Z-H
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A238 `D00040.t05` (train, turn 5)

- **utterance**: Grain Silo: inspect.
- **step**: ADD task inspect @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A239 `D00062.t01` (dev, turn 1)

- **utterance**: Watch Zone L (also known as sector lima).
- **step**: ADD task monitor @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A240 `D00062.t02` (dev, turn 2)

- **utterance**: Survey Zone K (also known as sector kilo).
- **step**: ADD task survey @ Z-K (declares Z-K)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A241 `D00062.t03` (dev, turn 3)

- **utterance**: Zone L is north of Zone K.
- **step**: ADD relation Z-L north_of Z-K
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A242 `D00062.t04` (dev, turn 4)

- **utterance**: Zone L is south of Zone K.
- **step**: ADD relation Z-L south_of Z-K
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A243 `D00062.t05` (dev, turn 5)

- **utterance**: Cancel the Zone L monitoring.
- **step**: REMOVE T-1 (ref 'the Zone L monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A244 `D00030.t01` (test, turn 1)

- **utterance**: Please sweep Zone M.
- **step**: ADD task survey @ Z-M (declares Z-M)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A245 `D00030.t02` (test, turn 2)

- **utterance**: Also, look for Zone R.
- **step**: ADD task search @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A246 `D00030.t03` (test, turn 3)

- **utterance**: Zone M is north of Zone R.
- **step**: ADD relation Z-M north_of Z-R
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A247 `D00030.t04` (test, turn 4)

- **utterance**: Zone M is south of Zone R.
- **step**: ADD relation Z-M south_of Z-R
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A248 `D00030.t05` (test, turn 5)

- **utterance**: Forget it, scrap the Zone M survey.
- **step**: REMOVE T-1 (ref 'the Zone M survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A249 `D00014.t01` (train, turn 1)

- **utterance**: I want you to watch Zone J.
- **step**: ADD task monitor @ Z-J (declares Z-J)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A250 `D00014.t02` (train, turn 2)

- **utterance**: Zone F: search.
- **step**: ADD task search @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A251 `D00014.t03` (train, turn 3)

- **utterance**: Zone J is north of Zone F.
- **step**: ADD relation Z-J north_of Z-F
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A252 `D00014.t04` (train, turn 4)

- **utterance**: Zone J is south of Zone F.
- **step**: ADD relation Z-J south_of Z-F
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A253 `D00014.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Zone J monitoring.
- **step**: REMOVE T-1 (ref 'the Zone J monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A254 `D00046.t01` (train, turn 1)

- **utterance**: I want you to patrol Zone B (also known as sector bravo).
- **step**: ADD task patrol @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A255 `D00046.t02` (train, turn 2)

- **utterance**: Zone I: inspect.
- **step**: ADD task inspect @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A256 `D00046.t03` (train, turn 3)

- **utterance**: Zone B is north of Zone I.
- **step**: ADD relation Z-B north_of Z-I
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A257 `D00046.t04` (train, turn 4)

- **utterance**: Zone B is south of Zone I.
- **step**: ADD relation Z-B south_of Z-I
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A258 `D00046.t05` (train, turn 5)

- **utterance**: Cancel the Zone B patrol.
- **step**: REMOVE T-1 (ref 'the Zone B patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A259 `D00063.t01` (dev, turn 1)

- **utterance**: Scan Zone L (also known as sector lima).
- **step**: ADD task survey @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A260 `D00063.t02` (dev, turn 2)

- **utterance**: Scan Zone T.
- **step**: ADD task survey @ Z-T (declares Z-T)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A261 `D00063.t03` (dev, turn 3)

- **utterance**: Scan Zone L.
- **step**: ADD task survey @ Z-L
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A262 `D00063.t04` (dev, turn 4)

- **utterance**: On second thought, move the Zone T survey to Zone L.
- **step**: MODIFY T-2 target -> Z-L (ref 'the Zone T survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A263 `D00063.t05` (dev, turn 5)

- **utterance**: Survey Zone L as backup.
- **step**: ADD task survey @ Z-L role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A264 `D00063.t06` (dev, turn 6)

- **utterance**: Cancel the Zone T survey.
- **step**: REMOVE T-2 (ref 'the Zone T survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A265 `D00031.t01` (test, turn 1)

- **utterance**: Zone T, check it.
- **step**: ADD task inspect @ Z-T (declares Z-T)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A266 `D00031.t02` (test, turn 2)

- **utterance**: Go ahead and check Zone U.
- **step**: ADD task inspect @ Z-U (declares Z-U)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A267 `D00031.t03` (test, turn 3)

- **utterance**: Go ahead and inspect Zone T.
- **step**: ADD task inspect @ Z-T
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A268 `D00031.t04` (test, turn 4)

- **utterance**: Change of plan: move the Zone U inspection over to Zone T.
- **step**: MODIFY T-2 target -> Z-T (ref 'the Zone U inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A269 `D00031.t05` (test, turn 5)

- **utterance**: Go ahead and check Zone T as a backup.
- **step**: ADD task inspect @ Z-T role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A270 `D00031.t06` (test, turn 6)

- **utterance**: Please cancel the Zone U inspection entirely.
- **step**: REMOVE T-2 (ref 'the Zone U inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A271 `D00015.t01` (train, turn 1)

- **utterance**: Please patrol Zone H.
- **step**: ADD task patrol @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A272 `D00015.t02` (train, turn 2)

- **utterance**: Zone F: patrol.
- **step**: ADD task patrol @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A273 `D00015.t03` (train, turn 3)

- **utterance**: Patrol Zone H.
- **step**: ADD task patrol @ Z-H
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A274 `D00015.t04` (train, turn 4)

- **utterance**: On second thought, move the Zone F patrol to Zone H.
- **step**: MODIFY T-2 target -> Z-H (ref 'the Zone F patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A275 `D00015.t05` (train, turn 5)

- **utterance**: Patrol Zone H as a backup.
- **step**: ADD task patrol @ Z-H role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A276 `D00015.t06` (train, turn 6)

- **utterance**: Drop the Zone F patrol.
- **step**: REMOVE T-2 (ref 'the Zone F patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A277 `D00047.t01` (train, turn 1)

- **utterance**: Also, check Zone D.
- **step**: ADD task inspect @ Z-D (declares Z-D)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A278 `D00047.t02` (train, turn 2)

- **utterance**: Also, inspect Zone F.
- **step**: ADD task inspect @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A279 `D00047.t03` (train, turn 3)

- **utterance**: Check Zone D.
- **step**: ADD task inspect @ Z-D
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A280 `D00047.t04` (train, turn 4)

- **utterance**: Move the Zone F inspection to Zone D.
- **step**: MODIFY T-2 target -> Z-D (ref 'the Zone F inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A281 `D00047.t05` (train, turn 5)

- **utterance**: Please check Zone D as a backup.
- **step**: ADD task inspect @ Z-D role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A282 `D00047.t06` (train, turn 6)

- **utterance**: Forget it, cancel the Zone F inspection.
- **step**: REMOVE T-2 (ref 'the Zone F inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A283 `D00052.t01` (dev, turn 1)

- **utterance**: Zone S: patrol from 09:00 to 09:30.
- **step**: ADD task patrol @ Z-S (declares Z-S) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A284 `D00052.t02` (dev, turn 2)

- **utterance**: I want you to inspect Coastal Hangar.
- **step**: ADD task inspect @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A285 `D00052.t03` (dev, turn 3)

- **utterance**: Keep the Zone S patrol from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A286 `D00052.t04` (dev, turn 4)

- **utterance**: Do that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A287 `D00020.t01` (test, turn 1)

- **utterance**: Go ahead and observe Zone S for 10 minutes.
- **step**: ADD task monitor @ Z-S (declares Z-S) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A288 `D00020.t02` (test, turn 2)

- **utterance**: Next up, Radar Dome needs a patrol.
- **step**: ADD task patrol @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A289 `D00020.t03` (test, turn 3)

- **utterance**: The Zone S monitoring runs for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A290 `D00020.t04` (test, turn 4)

- **utterance**: Schedule that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A291 `D00004.t01` (train, turn 1)

- **utterance**: Survey Zone G from 09:00 to 09:30.
- **step**: ADD task survey @ Z-G (declares Z-G) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A292 `D00004.t02` (train, turn 2)

- **utterance**: I want you to watch Water Plant.
- **step**: ADD task monitor @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A293 `D00004.t03` (train, turn 3)

- **utterance**: Keep the Zone G survey by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A294 `D00004.t04` (train, turn 4)

- **utterance**: Keep it for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A295 `D00036.t01` (train, turn 1)

- **utterance**: Also, watch Zone J for 10 minutes.
- **step**: ADD task monitor @ Z-J (declares Z-J) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A296 `D00036.t02` (train, turn 2)

- **utterance**: East Depot: survey.
- **step**: ADD task survey @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A297 `D00036.t03` (train, turn 3)

- **utterance**: Do the Zone J monitoring for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A298 `D00036.t04` (train, turn 4)

- **utterance**: Keep that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A299 `D00060.t01` (dev, turn 1)

- **utterance**: Zone U: check from 12:00 to 13:00.
- **step**: ADD task inspect @ Z-U (declares Z-U) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A300 `D00060.t02` (dev, turn 2)

- **utterance**: Also, survey Lighthouse Tower from 09:00 to 09:30.
- **step**: ADD task survey @ S-LIGHTHOUSE (declares S-LIGHTHOUSE) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A301 `D00060.t03` (dev, turn 3)

- **utterance**: Start the Lighthouse Tower survey after the Zone U inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A302 `D00060.t04` (dev, turn 4)

- **utterance**: Heads up: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A303 `D00060.t05` (dev, turn 5)

- **utterance**: Please scan Zone L (also known as sector lima).
- **step**: ADD task survey @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A304 `D00060.t06` (dev, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A305 `D00028.t01` (test, turn 1)

- **utterance**: Please check Zone P from 12:00 to 13:00.
- **step**: ADD task inspect @ Z-P (declares Z-P) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A306 `D00028.t02` (test, turn 2)

- **utterance**: Survey Coastal Hangar from 09:00 to 09:30.
- **step**: ADD task survey @ S-COASTAL (declares S-COASTAL) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A307 `D00028.t03` (test, turn 3)

- **utterance**: Do the Coastal Hangar survey only after the Zone P inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=['hard_temporal', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A308 `D00028.t04` (test, turn 4)

- **utterance**: Heads up: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A309 `D00028.t05` (test, turn 5)

- **utterance**: Also, survey Zone Q.
- **step**: ADD task survey @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A310 `D00028.t06` (test, turn 6)

- **utterance**: Do it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=['hard_temporal', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A311 `D00012.t01` (train, turn 1)

- **utterance**: Survey Zone I from 12:00 to 13:00.
- **step**: ADD task survey @ Z-I (declares Z-I) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A312 `D00012.t02` (train, turn 2)

- **utterance**: Inspect North Tower (also known as the tower) from 09:00 to 09:30.
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A313 `D00012.t03` (train, turn 3)

- **utterance**: Do the North Tower inspection only after the Zone I survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A314 `D00012.t04` (train, turn 4)

- **utterance**: No flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A315 `D00012.t05` (train, turn 5)

- **utterance**: Search Zone E.
- **step**: ADD task search @ Z-E (declares Z-E)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A316 `D00012.t06` (train, turn 6)

- **utterance**: Keep it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A317 `D00044.t01` (train, turn 1)

- **utterance**: Zone G: watch from 12:00 to 13:00.
- **step**: ADD task monitor @ Z-G (declares Z-G) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A318 `D00044.t02` (train, turn 2)

- **utterance**: Search Grain Silo from 09:00 to 09:30.
- **step**: ADD task search @ S-GRAIN-SILO (declares S-GRAIN-SILO) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A319 `D00044.t03` (train, turn 3)

- **utterance**: Do the Grain Silo search only after the Zone G monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A320 `D00044.t04` (train, turn 4)

- **utterance**: No flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A321 `D00044.t05` (train, turn 5)

- **utterance**: I want you to watch Zone H.
- **step**: ADD task monitor @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A322 `D00044.t06` (train, turn 6)

- **utterance**: Keep that one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A323 `D00059.t01` (dev, turn 1)

- **utterance**: Track the blue truck along Route Amber (also known as the amber corridor).
- **step**: ADD task track @ R-AMBER (declares R-AMBER) params={'subject': 'the blue truck'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A324 `D00059.t02` (dev, turn 2)

- **utterance**: Deliver the medical kit to Waypoint Lima.
- **step**: ADD task deliver @ W-LIMA (declares W-LIMA) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A325 `D00059.t03` (dev, turn 3)

- **utterance**: Make that the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A326 `D00059.t04` (dev, turn 4)

- **utterance**: Return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A327 `D00059.t05` (dev, turn 5)

- **utterance**: Make the Route Amber tracking the secondary target now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Amber tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A328 `D00059.t06` (dev, turn 6)

- **utterance**: Forget it, drop the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A329 `D00027.t01` (test, turn 1)

- **utterance**: The motorcade is moving along Route Violet - track it.
- **step**: ADD task track @ R-VIOLET (declares R-VIOLET) params={'subject': 'the motorcade'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A330 `D00027.t02` (test, turn 2)

- **utterance**: Take the medical kit to Waypoint Lima and deliver it.
- **step**: ADD task deliver @ W-LIMA (declares W-LIMA) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A331 `D00027.t03` (test, turn 3)

- **utterance**: Actually, make this one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A332 `D00027.t04` (test, turn 4)

- **utterance**: Afterwards, return to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A333 `D00027.t05` (test, turn 5)

- **utterance**: Make the Route Violet tracking second priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Violet tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A334 `D00027.t06` (test, turn 6)

- **utterance**: Let us drop the Home Pad return then.
- **step**: REMOVE T-3 (ref 'the Home Pad return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A335 `D00011.t01` (train, turn 1)

- **utterance**: Keep on the convoy: track it along Route Green.
- **step**: ADD task track @ R-GREEN (declares R-GREEN) params={'subject': 'the convoy'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A336 `D00011.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint Three: deliver it there.
- **step**: ADD task deliver @ W-THREE (declares W-THREE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A337 `D00011.t03` (train, turn 3)

- **utterance**: Make this one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A338 `D00011.t04` (train, turn 4)

- **utterance**: Return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A339 `D00011.t05` (train, turn 5)

- **utterance**: Actually, make the Route Green tracking second priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Green tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A340 `D00011.t06` (train, turn 6)

- **utterance**: Cancel the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A341 `D00043.t01` (train, turn 1)

- **utterance**: Follow the convoy along Route Gold.
- **step**: ADD task track @ R-GOLD (declares R-GOLD) params={'subject': 'the convoy'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A342 `D00043.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint Two: drop off it there.
- **step**: ADD task deliver @ W-TWO (declares W-TWO) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A343 `D00043.t03` (train, turn 3)

- **utterance**: Make that the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A344 `D00043.t04` (train, turn 4)

- **utterance**: When that is done, return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A345 `D00043.t05` (train, turn 5)

- **utterance**: Make the Route Gold tracking the secondary target now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Gold tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A346 `D00043.t06` (train, turn 6)

- **utterance**: Forget it, drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A347 `D00057.t01` (dev, turn 1)

- **utterance**: Also, search Zone S.
- **step**: ADD task search @ Z-S (declares Z-S)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A348 `D00057.t02` (dev, turn 2)

- **utterance**: Refuel at Zone S.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A349 `D00057.t03` (dev, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A350 `D00057.t04` (dev, turn 4)

- **utterance**: Check Lighthouse Tower.
- **step**: ADD task inspect @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A351 `D00057.t05` (dev, turn 5)

- **utterance**: Deploy the ground robots to Lighthouse Tower.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A352 `D00057.t06` (dev, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A353 `D00025.t01` (test, turn 1)

- **utterance**: One more thing - look for Zone U.
- **step**: ADD task search @ Z-U (declares Z-U)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A354 `D00025.t02` (test, turn 2)

- **utterance**: I would like you to paint Zone U.
- **step**: UNSUPPORTED action 'paint'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unsupported', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A355 `D00025.t03` (test, turn 3)

- **utterance**: Copy, carry on. Stand by.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A356 `D00025.t04` (test, turn 4)

- **utterance**: Next up, Ferry Terminal needs a patrol.
- **step**: ADD task patrol @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A357 `D00025.t05` (test, turn 5)

- **utterance**: I would like you to call the police to Ferry Terminal.
- **step**: UNSUPPORTED action 'call the police to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unsupported', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A358 `D00025.t06` (test, turn 6)

- **utterance**: Copy, carry on. Stand by.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A359 `D00009.t01` (train, turn 1)

- **utterance**: Zone B (also known as sector bravo): survey.
- **step**: ADD task survey @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A360 `D00009.t02` (train, turn 2)

- **utterance**: Refuel at Zone B.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A361 `D00009.t03` (train, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A362 `D00009.t04` (train, turn 4)

- **utterance**: Also, watch North Tower (also known as the tower).
- **step**: ADD task monitor @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A363 `D00009.t05` (train, turn 5)

- **utterance**: Refuel at North Tower.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A364 `D00009.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A365 `D00041.t01` (train, turn 1)

- **utterance**: Please survey Zone I.
- **step**: ADD task survey @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A366 `D00041.t02` (train, turn 2)

- **utterance**: Deploy the ground robots to Zone I.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A367 `D00041.t03` (train, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A368 `D00041.t04` (train, turn 4)

- **utterance**: I want you to inspect Rail Yard.
- **step**: ADD task inspect @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A369 `D00041.t05` (train, turn 5)

- **utterance**: Refuel at Rail Yard.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A370 `D00041.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

## Self-consistency repeats (answer blind; do not look up part A)

### R001 `D00062.t04` (dev, turn 4)

- **utterance**: Zone L is south of Zone K.
- **step**: ADD relation Z-L south_of Z-K
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R002 `D00045.t02` (train, turn 2)

- **utterance**: Inspect Water Plant and put it second.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R003 `D00043.t03` (train, turn 3)

- **utterance**: Make that the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R004 `D00009.t04` (train, turn 4)

- **utterance**: Also, watch North Tower (also known as the tower).
- **step**: ADD task monitor @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R005 `D00024.t04` (test, turn 4)

- **utterance**: Keep out of Zone R.
- **step**: ADD constraint avoid_zone @ Z-R
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R006 `D00021.t01` (test, turn 1)

- **utterance**: Inspect Zone L (also known as sector lima); that one is the top priority.
- **step**: ADD task inspect @ Z-L (declares Z-L) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R007 `D00041.t05` (train, turn 5)

- **utterance**: Refuel at Rail Yard.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R008 `D00013.t05` (train, turn 5)

- **utterance**: Make the Zone B monitoring priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Zone B monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R009 `D00010.t05` (train, turn 5)

- **utterance**: Please fly to Route Blue (also known as the blue corridor) as a backup.
- **step**: ADD task traverse @ R-BLUE (declares R-BLUE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R010 `D00029.t06` (test, turn 6)

- **utterance**: Make the Zone Q search the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone Q search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R011 `D00016.t05` (test, turn 5)

- **utterance**: We no longer need the Lighthouse Tower survey; scrap it.
- **step**: REMOVE T-2 (ref 'the Lighthouse Tower survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R012 `D00030.t02` (test, turn 2)

- **utterance**: Also, look for Zone R.
- **step**: ADD task search @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R013 `D00026.t08` (test, turn 8)

- **utterance**: One more thing - fly to Zone Q.
- **step**: ADD task traverse @ Z-Q
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R014 `D00055.t03` (dev, turn 3)

- **utterance**: Use UAV-8 (camera) for that one.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R015 `D00028.t05` (test, turn 5)

- **utterance**: Also, survey Zone Q.
- **step**: ADD task survey @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R016 `D00045.t03` (train, turn 3)

- **utterance**: Scan Zone I.
- **step**: ADD task survey @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R017 `D00048.t04` (dev, turn 4)

- **utterance**: On second thought, move the Zone R search to Zone S.
- **step**: MODIFY T-1 target -> Z-S (ref 'the Zone R search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R018 `D00057.t05` (dev, turn 5)

- **utterance**: Deploy the ground robots to Lighthouse Tower.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R019 `D00031.t03` (test, turn 3)

- **utterance**: Go ahead and inspect Zone T.
- **step**: ADD task inspect @ Z-T
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R020 `D00051.t01` (dev, turn 1)

- **utterance**: Monitor Zone K (also known as sector kilo) and patrol Zone R.
- **step**: ADD task monitor @ Z-K (declares Z-K) ; ADD task patrol @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R021 `D00047.t05` (train, turn 5)

- **utterance**: Please check Zone D as a backup.
- **step**: ADD task inspect @ Z-D role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R022 `D00032.t05` (train, turn 5)

- **utterance**: Cancel the Water Plant monitoring.
- **step**: REMOVE T-2 (ref 'the Water Plant monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R023 `D00019.t01` (test, turn 1)

- **utterance**: Examine Zone V, then circle Zone P.
- **step**: ADD task inspect @ Z-V (declares Z-V) ; ADD task patrol @ Z-P (declares Z-P)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound', 'ood_lexical'] hard_sets=['hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R024 `D00052.t01` (dev, turn 1)

- **utterance**: Zone S: patrol from 09:00 to 09:30.
- **step**: ADD task patrol @ Z-S (declares Z-S) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R025 `D00012.t04` (train, turn 4)

- **utterance**: No flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R026 `D00029.t03` (test, turn 3)

- **utterance**: Please scan Zone P.
- **step**: ADD task survey @ Z-P (declares Z-P)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R027 `D00014.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Zone J monitoring.
- **step**: REMOVE T-1 (ref 'the Zone J monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R028 `D00058.t01` (dev, turn 1)

- **utterance**: Inspect Zone T and put it first.
- **step**: ADD task inspect @ Z-T (declares Z-T) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R029 `D00050.t04` (dev, turn 4)

- **utterance**: Override that restriction; enter Zone T for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-T window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R030 `D00044.t05` (train, turn 5)

- **utterance**: I want you to watch Zone H.
- **step**: ADD task monitor @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R031 `D00001.t02` (train, turn 2)

- **utterance**: Please watch Rail Yard.
- **step**: ADD task monitor @ S-RAIL-YARD
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R032 `D00009.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R033 `D00020.t01` (test, turn 1)

- **utterance**: Go ahead and observe Zone S for 10 minutes.
- **step**: ADD task monitor @ Z-S (declares Z-S) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R034 `D00059.t06` (dev, turn 6)

- **utterance**: Forget it, drop the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R035 `D00012.t03` (train, turn 3)

- **utterance**: Do the North Tower inspection only after the Zone I survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R036 `D00056.t05` (dev, turn 5)

- **utterance**: I want you to survey Coastal Hangar.
- **step**: ADD task survey @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R037 `D00050.t03` (dev, turn 3)

- **utterance**: Please fly to Zone T for 30 seconds.
- **step**: ADD task traverse @ Z-T window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

