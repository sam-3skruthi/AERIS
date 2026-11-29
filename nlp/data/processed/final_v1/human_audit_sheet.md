# Human audit sheet

- seed: 0; per (family, split) cell: 20; items: 960; self-consistency repeats: 96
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

- ambiguity_clarification / dev: 20
- ambiguity_clarification / test: 20
- ambiguity_clarification / train: 20
- basic_lifecycle / dev: 20
- basic_lifecycle / test: 20
- basic_lifecycle / train: 20
- constraint_conflict_override / dev: 20
- constraint_conflict_override / test: 20
- constraint_conflict_override / train: 20
- declaration_and_alias / dev: 20
- declaration_and_alias / test: 20
- declaration_and_alias / train: 20
- dependency / dev: 20
- dependency / test: 20
- dependency / train: 20
- long_mixed / dev: 20
- long_mixed / test: 20
- long_mixed / train: 20
- priority_strict / dev: 20
- priority_strict / test: 20
- priority_strict / train: 20
- reprioritization / dev: 20
- reprioritization / test: 20
- reprioritization / train: 20
- resource / dev: 20
- resource / test: 20
- resource / train: 20
- spatial / dev: 20
- spatial / test: 20
- spatial / train: 20
- spatial_contradiction / dev: 20
- spatial_contradiction / test: 20
- spatial_contradiction / train: 20
- task_duplication / dev: 20
- task_duplication / test: 20
- task_duplication / train: 20
- temporal / dev: 20
- temporal / test: 20
- temporal / train: 20
- temporal_conflicts / dev: 20
- temporal_conflicts / test: 20
- temporal_conflicts / train: 20
- track_deliver_rtb / dev: 20
- track_deliver_rtb / test: 20
- track_deliver_rtb / train: 20
- unsupported_and_noop / dev: 20
- unsupported_and_noop / test: 20
- unsupported_and_noop / train: 20

## Items

### A001 `D00133.t04` (dev, turn 4)

- **utterance**: Make the other one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A002 `D00135.t04` (dev, turn 4)

- **utterance**: Make the other one the highest priority.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A003 `D00342.t01` (dev, turn 1)

- **utterance**: Watch Sector 22 and patrol Reservoir Field.
- **step**: ADD task monitor @ Z-22 (declares Z-22) ; ADD task patrol @ Z-RESERVOIR (declares Z-RESERVOIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A004 `D00344.t07` (dev, turn 7)

- **utterance**: Ridge Station.
- **step**: ANSWER 'Ridge Station' -> MODIFY T-3 target -> Z-R (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A005 `D00346.t04` (dev, turn 4)

- **utterance**: Make the other one the highest priority now.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A006 `D00552.t03` (dev, turn 3)

- **utterance**: The first one.
- **step**: ANSWER 'the first one' -> MODIFY T-1 target -> Z-LAKESHORE (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A007 `D00553.t01` (dev, turn 1)

- **utterance**: Monitor Sector 21, then patrol Sector 25.
- **step**: ADD task monitor @ Z-21 (declares Z-21) ; ADD task patrol @ Z-25 (declares Z-25)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A008 `D00555.t01` (dev, turn 1)

- **utterance**: Check Zone M and patrol Zone N.
- **step**: ADD task inspect @ Z-M (declares Z-M) ; ADD task patrol @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A009 `D00556.t01` (dev, turn 1)

- **utterance**: Inspect Sector 25 and patrol Sector 22.
- **step**: ADD task inspect @ Z-25 (declares Z-25) ; ADD task patrol @ Z-22 (declares Z-22)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A010 `D00556.t06` (dev, turn 6)

- **utterance**: Move that one to Terrace Sector.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A011 `D00762.t03` (dev, turn 3)

- **utterance**: I mean T-1.
- **step**: ANSWER 'T-1' -> MODIFY T-1 target -> Z-HEATH (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A012 `D00764.t04` (dev, turn 4)

- **utterance**: Make the other one the highest priority.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A013 `D00764.t06` (dev, turn 6)

- **utterance**: Move that one to Zone P.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A014 `D00765.t04` (dev, turn 4)

- **utterance**: Make the other one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A015 `D00765.t05` (dev, turn 5)

- **utterance**: Survey Beacon Mast and inspect Radar Dome.
- **step**: ADD task survey @ S-BEACON (declares S-BEACON) ; ADD task inspect @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A016 `D00973.t03` (dev, turn 3)

- **utterance**: The first one.
- **step**: ANSWER 'the first one' -> MODIFY T-1 target -> Z-28 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A017 `D00974.t05` (dev, turn 5)

- **utterance**: Scan Lighthouse Tower, then check Ore Warehouse.
- **step**: ADD task survey @ S-LIGHTHOUSE (declares S-LIGHTHOUSE) ; ADD task inspect @ S-ORE (declares S-ORE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A018 `D01184.t05` (dev, turn 5)

- **utterance**: Inspect Weir Station, then check River Bridge.
- **step**: ADD task inspect @ S-WEIR (declares S-WEIR) ; ADD task inspect @ S-RIVER (declares S-RIVER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A019 `D01184.t06` (dev, turn 6)

- **utterance**: On second thought, move that one to Sector 26.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A020 `D01185.t05` (dev, turn 5)

- **utterance**: Watch Coastal Hangar and inspect Harbour Mast (also known as the mast).
- **step**: ADD task monitor @ S-COASTAL (declares S-COASTAL) ; ADD task inspect @ S-HARBOUR (declares S-HARBOUR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A021 `D00050.t05` (test, turn 5)

- **utterance**: First check Old Quarry (also known as the pit); after that inspect Reactor Building.
- **step**: ADD task inspect @ S-OLD-QUARRY (declares S-OLD-QUARRY) ; ADD task inspect @ S-REACTOR (declares S-REACTOR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A022 `D00051.t05` (test, turn 5)

- **utterance**: Watch Reactor Building and check Tide Gate.
- **step**: ADD task monitor @ S-REACTOR (declares S-REACTOR) ; ADD task inspect @ S-TIDE-GATE (declares S-TIDE-GATE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=['hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A023 `D00258.t03` (test, turn 3)

- **utterance**: I mean the Zone Y inspection.
- **step**: ANSWER 'the Zone Y inspection' -> MODIFY T-1 target -> Z-PRAIRIE (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A024 `D00262.t02` (test, turn 2)

- **utterance**: Redirect that one to Zone U.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_lexical'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A025 `D00469.t03` (test, turn 3)

- **utterance**: The one I meant is Glacier Sector.
- **step**: ANSWER 'Glacier Sector' -> MODIFY T-1 target -> Z-37 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference', 'ood_pattern'] hard_sets=['hard_clarification_continuation', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A026 `D00469.t04` (test, turn 4)

- **utterance**: Make the other one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A027 `D00470.t01` (test, turn 1)

- **utterance**: First sweep Sector 32 (also known as the thirty-two); after that circle Zone V.
- **step**: ADD task survey @ Z-32 (declares Z-32) ; ADD task patrol @ Z-V (declares Z-V)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A028 `D00470.t07` (test, turn 7)

- **utterance**: The Old Quarry patrol, obviously.
- **step**: ANSWER 'the Old Quarry patrol' -> MODIFY T-3 target -> Z-T (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference', 'ood_pattern'] hard_sets=['hard_clarification_continuation', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A029 `D00678.t07` (test, turn 7)

- **utterance**: T-4, obviously.
- **step**: ANSWER 'T-4' -> MODIFY T-4 target -> Z-35 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference', 'ood_pattern'] hard_sets=['hard_clarification_continuation', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A030 `D00680.t02` (test, turn 2)

- **utterance**: Change of plan: move that one over to Sector 36.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_pattern'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A031 `D00682.t04` (test, turn 4)

- **utterance**: Mark the other one the main target.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A032 `D00888.t04` (test, turn 4)

- **utterance**: Set the other one number one.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A033 `D00890.t01` (test, turn 1)

- **utterance**: First watch Lagoon Area; after that patrol Sector 38.
- **step**: ADD task monitor @ Z-LAGOON (declares Z-LAGOON) ; ADD task patrol @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A034 `D00890.t03` (test, turn 3)

- **utterance**: The one I meant is T-1.
- **step**: ANSWER 'T-1' -> MODIFY T-1 target -> Z-36 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference', 'ood_pattern'] hard_sets=['hard_clarification_continuation', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A035 `D00891.t03` (test, turn 3)

- **utterance**: The first one.
- **step**: ANSWER 'the first one' -> MODIFY T-1 target -> Z-37 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A036 `D01098.t01` (test, turn 1)

- **utterance**: Two jobs: keep an eye on Relay Area; circle Sector 32 (also known as the thirty-two).
- **step**: ADD task monitor @ Z-RELAY (declares Z-RELAY) ; ADD task patrol @ Z-32 (declares Z-32)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A037 `D01098.t06` (test, turn 6)

- **utterance**: Change of plan: relocate that one over to Zone S (also known as sector sierra).
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A038 `D01099.t05` (test, turn 5)

- **utterance**: Examine Bell Tower and take a look at Mine Depot.
- **step**: ADD task inspect @ S-BELL (declares S-BELL) ; ADD task inspect @ S-MINE (declares S-MINE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound', 'ood_lexical'] hard_sets=['hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A039 `D01102.t02` (test, turn 2)

- **utterance**: Change of plan: move that one over to Sector 37.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference', 'ood_pattern'] hard_sets=['hard_coreference_ambiguity', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A040 `D01102.t05` (test, turn 5)

- **utterance**: Two jobs: inspect Bell Tower; inspect Steel Mill.
- **step**: ADD task inspect @ S-BELL (declares S-BELL) ; ADD task inspect @ S-STEEL-MILL (declares S-STEEL-MILL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound', 'ood_pattern'] hard_sets=['hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A041 `D00006.t02` (train, turn 2)

- **utterance**: Move that one to Sector 4.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A042 `D00008.t01` (train, turn 1)

- **utterance**: Watch Sector 6 and patrol Vineyard Area.
- **step**: ADD task monitor @ Z-6 (declares Z-6) ; ADD task patrol @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A043 `D00094.t01` (train, turn 1)

- **utterance**: Inspect Sector 5 and patrol Vineyard Area.
- **step**: ADD task inspect @ Z-5 (declares Z-5) ; ADD task patrol @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A044 `D00094.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Sector 6.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A045 `D00177.t05` (train, turn 5)

- **utterance**: Search Rail Yard and check Timber Warehouse.
- **step**: ADD task search @ S-RAIL-YARD (declares S-RAIL-YARD) ; ADD task inspect @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A046 `D00386.t07` (train, turn 7)

- **utterance**: West Station.
- **step**: ANSWER 'West Station' -> MODIFY T-4 target -> Z-2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A047 `D00388.t07` (train, turn 7)

- **utterance**: T-3.
- **step**: ANSWER 'T-3' -> MODIFY T-3 target -> Z-A (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A048 `D00510.t05` (train, turn 5)

- **utterance**: Patrol Timber Warehouse and inspect Rail Yard.
- **step**: ADD task patrol @ S-TIMBER (declares S-TIMBER) ; ADD task inspect @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A049 `D00513.t01` (train, turn 1)

- **utterance**: Scan Sector 6, then patrol Basin Field.
- **step**: ADD task survey @ Z-6 (declares Z-6) ; ADD task patrol @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A050 `D00638.t05` (train, turn 5)

- **utterance**: Search Wind Turbine and inspect Fuel Depot.
- **step**: ADD task search @ S-WIND-TURBINE (declares S-WIND-TURBINE) ; ADD task inspect @ S-FUEL (declares S-FUEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A051 `D00639.t06` (train, turn 6)

- **utterance**: Move that one to Sector 5.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A052 `D00807.t03` (train, turn 3)

- **utterance**: I mean T-2.
- **step**: ANSWER 'T-2' -> MODIFY T-2 target -> Z-PADDOCK (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A053 `D00850.t06` (train, turn 6)

- **utterance**: On second thought, move that one to Sector 3.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A054 `D00934.t06` (train, turn 6)

- **utterance**: Move that one to Sector 5.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A055 `D01016.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Sector 5.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A056 `D01057.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Zone E.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A057 `D01140.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Plaza Sector.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A058 `D01140.t06` (train, turn 6)

- **utterance**: Move that one to Zone I.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A059 `D01143.t01` (train, turn 1)

- **utterance**: Monitor Zone D and patrol Sector 2.
- **step**: ADD task monitor @ Z-D (declares Z-D) ; ADD task patrol @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A060 `D01228.t04` (train, turn 4)

- **utterance**: Actually, make the other one the top priority.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A061 `D00126.t02` (dev, turn 2)

- **utterance**: Inspect Ferry Terminal.
- **step**: ADD task inspect @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A062 `D00126.t03` (dev, turn 3)

- **utterance**: Make that the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A063 `D00126.t04` (dev, turn 4)

- **utterance**: Move the Terrace Sector search to Sector 28.
- **step**: MODIFY T-1 target -> Z-28 (ref 'the Terrace Sector search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A064 `D00126.t05` (dev, turn 5)

- **utterance**: Drop the Ferry Terminal inspection.
- **step**: REMOVE T-2 (ref 'the Ferry Terminal inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A065 `D00336.t01` (dev, turn 1)

- **utterance**: Sector 21: search.
- **step**: ADD task search @ Z-21 (declares Z-21)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A066 `D00336.t03` (dev, turn 3)

- **utterance**: Make that one the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A067 `D00336.t04` (dev, turn 4)

- **utterance**: Move the Sector 21 search to Zone K (also known as sector kilo).
- **step**: MODIFY T-1 target -> Z-K (ref 'the Sector 21 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A068 `D00336.t05` (dev, turn 5)

- **utterance**: Cancel the Boat House inspection.
- **step**: REMOVE T-2 (ref 'the Boat House inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A069 `D00546.t01` (dev, turn 1)

- **utterance**: Reservoir Field: search.
- **step**: ADD task search @ Z-RESERVOIR (declares Z-RESERVOIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A070 `D00546.t02` (dev, turn 2)

- **utterance**: Also, patrol Chapel Tower.
- **step**: ADD task patrol @ S-CHAPEL (declares S-CHAPEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A071 `D00546.t03` (dev, turn 3)

- **utterance**: Make this one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A072 `D00546.t05` (dev, turn 5)

- **utterance**: Forget it, cancel the Chapel Tower patrol.
- **step**: REMOVE T-2 (ref 'the Chapel Tower patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A073 `D00756.t01` (dev, turn 1)

- **utterance**: Search Sector 23.
- **step**: ADD task search @ Z-23 (declares Z-23)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A074 `D00756.t02` (dev, turn 2)

- **utterance**: Also, survey Chapel Tower.
- **step**: ADD task survey @ S-CHAPEL (declares S-CHAPEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A075 `D00756.t03` (dev, turn 3)

- **utterance**: Make that the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A076 `D00756.t05` (dev, turn 5)

- **utterance**: Drop the Chapel Tower survey.
- **step**: REMOVE T-2 (ref 'the Chapel Tower survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A077 `D00966.t03` (dev, turn 3)

- **utterance**: Make that the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A078 `D01176.t01` (dev, turn 1)

- **utterance**: Please search Terrace Sector.
- **step**: ADD task search @ Z-TERRACE (declares Z-TERRACE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A079 `D01176.t03` (dev, turn 3)

- **utterance**: Make this one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A080 `D01176.t05` (dev, turn 5)

- **utterance**: Drop the Weir Station inspection.
- **step**: REMOVE T-2 (ref 'the Weir Station inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A081 `D00042.t01` (test, turn 1)

- **utterance**: Also, search Zone U.
- **step**: ADD task search @ Z-U (declares Z-U)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A082 `D00042.t03` (test, turn 3)

- **utterance**: Actually, make this one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A083 `D00042.t04` (test, turn 4)

- **utterance**: Move the Zone U search to Sector 36.
- **step**: MODIFY T-1 target -> Z-36 (ref 'the Zone U search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A084 `D00252.t01` (test, turn 1)

- **utterance**: Also, search Zone S (also known as sector sierra).
- **step**: ADD task search @ Z-S (declares Z-S)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A085 `D00252.t02` (test, turn 2)

- **utterance**: Please watch Sea Bridge.
- **step**: ADD task monitor @ S-SEA (declares S-SEA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A086 `D00252.t03` (test, turn 3)

- **utterance**: Make it the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A087 `D00252.t05` (test, turn 5)

- **utterance**: Drop the Sea Bridge monitoring.
- **step**: REMOVE T-2 (ref 'the Sea Bridge monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A088 `D00462.t01` (test, turn 1)

- **utterance**: Search Sector 38.
- **step**: ADD task search @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A089 `D00462.t03` (test, turn 3)

- **utterance**: Make this one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A090 `D00462.t04` (test, turn 4)

- **utterance**: On second thought, move the Sector 38 search to Sector 36.
- **step**: MODIFY T-1 target -> Z-36 (ref 'the Sector 38 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A091 `D00462.t05` (test, turn 5)

- **utterance**: Forget it, drop the Tide Gate search.
- **step**: REMOVE T-2 (ref 'the Tide Gate search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A092 `D00672.t02` (test, turn 2)

- **utterance**: Also, monitor Airship Hangar.
- **step**: ADD task monitor @ S-AIRSHIP (declares S-AIRSHIP)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A093 `D00672.t03` (test, turn 3)

- **utterance**: Make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A094 `D00672.t04` (test, turn 4)

- **utterance**: Move the Summit Field search to Crater Sector.
- **step**: MODIFY T-1 target -> Z-CRATER (ref 'the Summit Field search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A095 `D00672.t05` (test, turn 5)

- **utterance**: Cancel the Airship Hangar monitoring.
- **step**: REMOVE T-2 (ref 'the Airship Hangar monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A096 `D00882.t03` (test, turn 3)

- **utterance**: Mark that the main target.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A097 `D00882.t05` (test, turn 5)

- **utterance**: Forget it, scrap the Salt Works search.
- **step**: REMOVE T-2 (ref 'the Salt Works search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A098 `D01092.t01` (test, turn 1)

- **utterance**: Go ahead and search Zone W.
- **step**: ADD task search @ Z-W (declares Z-W)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A099 `D01092.t03` (test, turn 3)

- **utterance**: Actually, make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A100 `D01092.t04` (test, turn 4)

- **utterance**: Change of plan: move the Zone W search over to Dune Area.
- **step**: MODIFY T-1 target -> Z-DUNE (ref 'the Zone W search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A101 `D00000.t05` (train, turn 5)

- **utterance**: Forget it, drop the Stone Bridge survey.
- **step**: REMOVE T-2 (ref 'the Stone Bridge survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A102 `D00084.t04` (train, turn 4)

- **utterance**: On second thought, move the Zone C search to Quarry Field.
- **step**: MODIFY T-1 target -> Z-QUARRY (ref 'the Zone C search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A103 `D00168.t01` (train, turn 1)

- **utterance**: I want you to search Zone A (also known as sector alpha).
- **step**: ADD task search @ Z-A (declares Z-A)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A104 `D00168.t02` (train, turn 2)

- **utterance**: Also, check North Tower (also known as the tower).
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A105 `D00210.t02` (train, turn 2)

- **utterance**: Scan West Station.
- **step**: ADD task survey @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A106 `D00210.t05` (train, turn 5)

- **utterance**: Forget it, cancel the West Station survey.
- **step**: REMOVE T-2 (ref 'the West Station survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A107 `D00378.t03` (train, turn 3)

- **utterance**: Actually, make it the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A108 `D00420.t01` (train, turn 1)

- **utterance**: Please search Basin Field.
- **step**: ADD task search @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A109 `D00420.t04` (train, turn 4)

- **utterance**: Move the Basin Field search to Marsh Area.
- **step**: MODIFY T-1 target -> Z-MARSH (ref 'the Basin Field search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A110 `D00504.t01` (train, turn 1)

- **utterance**: Basin Field: search.
- **step**: ADD task search @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A111 `D00714.t01` (train, turn 1)

- **utterance**: I want you to search Sector 3.
- **step**: ADD task search @ Z-3 (declares Z-3)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A112 `D00840.t01` (train, turn 1)

- **utterance**: Search Quarry Field.
- **step**: ADD task search @ Z-QUARRY (declares Z-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A113 `D00924.t02` (train, turn 2)

- **utterance**: West Station: inspect.
- **step**: ADD task inspect @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A114 `D00924.t03` (train, turn 3)

- **utterance**: Actually, make it the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A115 `D00924.t05` (train, turn 5)

- **utterance**: Drop the West Station inspection.
- **step**: REMOVE T-2 (ref 'the West Station inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A116 `D01050.t01` (train, turn 1)

- **utterance**: Search Zone C.
- **step**: ADD task search @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A117 `D01134.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Signal Mast patrol.
- **step**: REMOVE T-2 (ref 'the Signal Mast patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A118 `D01218.t02` (train, turn 2)

- **utterance**: I want you to scan Stone Bridge.
- **step**: ADD task survey @ S-STONE (declares S-STONE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A119 `D01218.t03` (train, turn 3)

- **utterance**: Actually, make that the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A120 `D01218.t05` (train, turn 5)

- **utterance**: Drop the Stone Bridge survey.
- **step**: REMOVE T-2 (ref 'the Stone Bridge survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A121 `D00130.t03` (dev, turn 3)

- **utterance**: Fly to Lakeshore Field for 30 seconds.
- **step**: ADD task traverse @ Z-LAKESHORE window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A122 `D00131.t03` (dev, turn 3)

- **utterance**: Fly to Zone P for 30 seconds.
- **step**: ADD task traverse @ Z-P window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A123 `D00339.t03` (dev, turn 3)

- **utterance**: Please enter Zone N for 30 seconds.
- **step**: ADD task traverse @ Z-N window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A124 `D00341.t01` (dev, turn 1)

- **utterance**: Patrol Sector 23.
- **step**: ADD task patrol @ Z-23 (declares Z-23)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A125 `D00548.t01` (dev, turn 1)

- **utterance**: Please inspect Lakeshore Field.
- **step**: ADD task inspect @ Z-LAKESHORE (declares Z-LAKESHORE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A126 `D00549.t03` (dev, turn 3)

- **utterance**: Please enter Reservoir Field for 30 seconds.
- **step**: ADD task traverse @ Z-RESERVOIR window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A127 `D00549.t04` (dev, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A128 `D00550.t02` (dev, turn 2)

- **utterance**: Do not enter Zone N.
- **step**: ADD constraint avoid_zone @ Z-N
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A129 `D00758.t01` (dev, turn 1)

- **utterance**: Search Zone Q.
- **step**: ADD task search @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A130 `D00759.t01` (dev, turn 1)

- **utterance**: Inspect Sector 27.
- **step**: ADD task inspect @ Z-27 (declares Z-27)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A131 `D00760.t02` (dev, turn 2)

- **utterance**: Avoid Sector 28.
- **step**: ADD constraint avoid_zone @ Z-28
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A132 `D00760.t03` (dev, turn 3)

- **utterance**: Please enter Sector 28 for 30 seconds.
- **step**: ADD task traverse @ Z-28 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A133 `D00969.t01` (dev, turn 1)

- **utterance**: I want you to search Reservoir Field.
- **step**: ADD task search @ Z-RESERVOIR (declares Z-RESERVOIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A134 `D00969.t02` (dev, turn 2)

- **utterance**: Important: avoid Sector 23.
- **step**: ADD constraint avoid_zone @ Z-23
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A135 `D00969.t05` (dev, turn 5)

- **utterance**: Also, fly to Sector 23.
- **step**: ADD task traverse @ Z-23
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A136 `D00970.t02` (dev, turn 2)

- **utterance**: Avoid Reservoir Field.
- **step**: ADD constraint avoid_zone @ Z-RESERVOIR
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A137 `D00970.t04` (dev, turn 4)

- **utterance**: Override that restriction; enter Reservoir Field for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-RESERVOIR window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A138 `D00971.t02` (dev, turn 2)

- **utterance**: Avoid Zone O.
- **step**: ADD constraint avoid_zone @ Z-O
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A139 `D01178.t03` (dev, turn 3)

- **utterance**: Please enter Sector 28 for 30 seconds.
- **step**: ADD task traverse @ Z-28 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A140 `D01181.t03` (dev, turn 3)

- **utterance**: Please enter Sector 25 for 30 seconds.
- **step**: ADD task traverse @ Z-25 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A141 `D00044.t03` (test, turn 3)

- **utterance**: Please fly to Sector 32 for 30 seconds.
- **step**: ADD task traverse @ Z-32 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=['hard_contradiction', 'hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A142 `D00045.t02` (test, turn 2)

- **utterance**: Avoid Lagoon Area.
- **step**: ADD constraint avoid_zone @ Z-LAGOON
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A143 `D00045.t04` (test, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A144 `D00046.t04` (test, turn 4)

- **utterance**: Waive that restriction and proceed to Zone V for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-V window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A145 `D00047.t02` (test, turn 2)

- **utterance**: Rule for today: do not enter Glacier Sector.
- **step**: ADD constraint avoid_zone @ Z-GLACIER
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A146 `D00254.t02` (test, turn 2)

- **utterance**: Important: avoid Summit Field.
- **step**: ADD constraint avoid_zone @ Z-SUMMIT
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A147 `D00255.t01` (test, turn 1)

- **utterance**: Next up, Zone W needs a monitoring.
- **step**: ADD task monitor @ Z-W (declares Z-W)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A148 `D00256.t03` (test, turn 3)

- **utterance**: Enter Sector 35 for 30 seconds.
- **step**: ADD task traverse @ Z-35 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=['hard_contradiction', 'hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A149 `D00464.t01` (test, turn 1)

- **utterance**: Go ahead and keep an eye on Zone X.
- **step**: ADD task monitor @ Z-X (declares Z-X)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A150 `D00466.t01` (test, turn 1)

- **utterance**: Zone X: watch.
- **step**: ADD task monitor @ Z-X (declares Z-X)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A151 `D00467.t02` (test, turn 2)

- **utterance**: Rule for today: avoid Zone Y.
- **step**: ADD constraint avoid_zone @ Z-Y
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A152 `D00675.t01` (test, turn 1)

- **utterance**: Go ahead and keep an eye on Prairie Field.
- **step**: ADD task monitor @ Z-PRAIRIE (declares Z-PRAIRIE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A153 `D00884.t03` (test, turn 3)

- **utterance**: Please proceed to Sector 36 for 30 seconds.
- **step**: ADD task traverse @ Z-36 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_temporal', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A154 `D00885.t04` (test, turn 4)

- **utterance**: Waive that restriction and head to Delta Field for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-DELTA window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A155 `D00886.t04` (test, turn 4)

- **utterance**: I am waiving that restriction: head to Zone S for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-S window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A156 `D00887.t04` (test, turn 4)

- **utterance**: Override that restriction and enter Zone U for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-U window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A157 `D01095.t02` (test, turn 2)

- **utterance**: Standing order - stay out of Sector 31.
- **step**: ADD constraint avoid_zone @ Z-31
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A158 `D01095.t04` (test, turn 4)

- **utterance**: Right, lift that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A159 `D01095.t05` (test, turn 5)

- **utterance**: One more thing - proceed to Sector 31.
- **step**: ADD task traverse @ Z-31
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A160 `D01096.t03` (test, turn 3)

- **utterance**: Go ahead and enter Delta Field for 30 seconds.
- **step**: ADD task traverse @ Z-DELTA window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A161 `D00004.t04` (train, turn 4)

- **utterance**: Override that restriction and fly to Zone H for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-H window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A162 `D00005.t02` (train, turn 2)

- **utterance**: Important: avoid Zone D.
- **step**: ADD constraint avoid_zone @ Z-D
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A163 `D00086.t03` (train, turn 3)

- **utterance**: Please enter Zone I for 30 seconds.
- **step**: ADD task traverse @ Z-I window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A164 `D00089.t03` (train, turn 3)

- **utterance**: Please enter Sector 3 for 30 seconds.
- **step**: ADD task traverse @ Z-3 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A165 `D00171.t01` (train, turn 1)

- **utterance**: Patrol Paddock Area.
- **step**: ADD task patrol @ Z-PADDOCK (declares Z-PADDOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A166 `D00173.t01` (train, turn 1)

- **utterance**: Check Zone C.
- **step**: ADD task inspect @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A167 `D00212.t02` (train, turn 2)

- **utterance**: Important: do not enter Zone C.
- **step**: ADD constraint avoid_zone @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A168 `D00214.t01` (train, turn 1)

- **utterance**: Watch Sector 3.
- **step**: ADD task monitor @ Z-3 (declares Z-3)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A169 `D00214.t03` (train, turn 3)

- **utterance**: Please fly to Marsh Area for 30 seconds.
- **step**: ADD task traverse @ Z-MARSH window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A170 `D00215.t01` (train, turn 1)

- **utterance**: Sector 2: monitor.
- **step**: ADD task monitor @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A171 `D00382.t04` (train, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A172 `D00383.t01` (train, turn 1)

- **utterance**: Zone D: search.
- **step**: ADD task search @ Z-D (declares Z-D)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A173 `D00383.t04` (train, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A174 `D00423.t03` (train, turn 3)

- **utterance**: Please fly to Zone G for 30 seconds.
- **step**: ADD task traverse @ Z-G window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A175 `D00800.t03` (train, turn 3)

- **utterance**: Please fly to Sector 3 for 30 seconds.
- **step**: ADD task traverse @ Z-3 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A176 `D00803.t02` (train, turn 2)

- **utterance**: Important: avoid Zone C.
- **step**: ADD constraint avoid_zone @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A177 `D00845.t01` (train, turn 1)

- **utterance**: Check Vineyard Area.
- **step**: ADD task inspect @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A178 `D01011.t03` (train, turn 3)

- **utterance**: Please enter Zone F for 30 seconds.
- **step**: ADD task traverse @ Z-F window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A179 `D01137.t01` (train, turn 1)

- **utterance**: I want you to check Zone H.
- **step**: ADD task inspect @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A180 `D01220.t05` (train, turn 5)

- **utterance**: Enter Zone J.
- **step**: ADD task traverse @ Z-J
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A181 `D00127.t02` (dev, turn 2)

- **utterance**: Ferry Terminal: search.
- **step**: ADD task search @ S-FERRY-TERMINAL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A182 `D00127.t03` (dev, turn 3)

- **utterance**: Also, check Sector 24 as backup.
- **step**: ADD task inspect @ Z-24 (declares Z-24) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A183 `D00127.t04` (dev, turn 4)

- **utterance**: Also, enter Route Amber (also known as the amber corridor).
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A184 `D00127.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the highest priority.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A185 `D00337.t01` (dev, turn 1)

- **utterance**: There is a new structure called Canal Lock.
- **step**: DECLARE entity S-CANAL-LOCK (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A186 `D00337.t02` (dev, turn 2)

- **utterance**: Please patrol Canal Lock.
- **step**: ADD task patrol @ S-CANAL-LOCK
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A187 `D00337.t03` (dev, turn 3)

- **utterance**: Please patrol Sector 24 as a backup.
- **step**: ADD task patrol @ Z-24 (declares Z-24) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A188 `D00337.t04` (dev, turn 4)

- **utterance**: Please enter Route Amber (also known as the amber corridor).
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A189 `D00337.t05` (dev, turn 5)

- **utterance**: Actually, make the amber corridor the highest priority.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A190 `D00547.t02` (dev, turn 2)

- **utterance**: Inspect Beacon Mast.
- **step**: ADD task inspect @ S-BEACON
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A191 `D00547.t04` (dev, turn 4)

- **utterance**: Also, fly to Route Amber (also known as the amber corridor).
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A192 `D00547.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the top priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A193 `D00757.t01` (dev, turn 1)

- **utterance**: Introduce Chapel Tower as a new structure.
- **step**: DECLARE entity S-CHAPEL (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A194 `D00757.t02` (dev, turn 2)

- **utterance**: Chapel Tower: watch.
- **step**: ADD task monitor @ S-CHAPEL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A195 `D00757.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A196 `D00967.t01` (dev, turn 1)

- **utterance**: Introduce Ridge Station as a new structure.
- **step**: DECLARE entity S-RIDGE (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A197 `D00967.t03` (dev, turn 3)

- **utterance**: Also, survey Heath Area as backup.
- **step**: ADD task survey @ Z-HEATH (declares Z-HEATH) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A198 `D00967.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the top priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A199 `D01177.t02` (dev, turn 2)

- **utterance**: Please inspect Radar Dome.
- **step**: ADD task inspect @ S-RADAR-DOME
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A200 `D01177.t03` (dev, turn 3)

- **utterance**: I want you to patrol Sector 22 as a backup.
- **step**: ADD task patrol @ Z-22 (declares Z-22) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A201 `D00043.t02` (test, turn 2)

- **utterance**: Please inspect Tide Gate.
- **step**: ADD task inspect @ S-TIDE-GATE
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A202 `D00043.t03` (test, turn 3)

- **utterance**: I want you to search Dune Area as a backup.
- **step**: ADD task search @ Z-DUNE (declares Z-DUNE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A203 `D00253.t01` (test, turn 1)

- **utterance**: Define Bell Tower as a new structure.
- **step**: DECLARE entity S-BELL (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A204 `D00253.t02` (test, turn 2)

- **utterance**: Bell Tower, survey it.
- **step**: ADD task survey @ S-BELL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A205 `D00253.t03` (test, turn 3)

- **utterance**: One more thing - search Sector 35 as backup.
- **step**: ADD task search @ Z-35 (declares Z-35) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A206 `D00253.t04` (test, turn 4)

- **utterance**: One more thing - enter Route Ivory (also known as the ivory corridor).
- **step**: ADD task traverse @ R-IVORY (declares R-IVORY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A207 `D00253.t05` (test, turn 5)

- **utterance**: Make the ivory corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the ivory corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A208 `D00463.t01` (test, turn 1)

- **utterance**: Note a new structure: Sea Bridge.
- **step**: DECLARE entity S-SEA (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A209 `D00673.t01` (test, turn 1)

- **utterance**: Note a new structure: Airship Hangar.
- **step**: DECLARE entity S-AIRSHIP (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A210 `D00673.t02` (test, turn 2)

- **utterance**: Go ahead and monitor Airship Hangar.
- **step**: ADD task monitor @ S-AIRSHIP
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A211 `D00673.t03` (test, turn 3)

- **utterance**: Go ahead and inspect Prairie Field as a backup.
- **step**: ADD task inspect @ Z-PRAIRIE (declares Z-PRAIRIE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A212 `D00673.t04` (test, turn 4)

- **utterance**: Next up, Route Ivory (also known as the ivory corridor) needs a flight.
- **step**: ADD task traverse @ R-IVORY (declares R-IVORY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A213 `D00673.t05` (test, turn 5)

- **utterance**: Make the ivory corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the ivory corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A214 `D00883.t01` (test, turn 1)

- **utterance**: There is a new structure called Cliff Station.
- **step**: DECLARE entity S-CLIFF (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A215 `D00883.t02` (test, turn 2)

- **utterance**: Also, search Cliff Station.
- **step**: ADD task search @ S-CLIFF
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A216 `D00883.t03` (test, turn 3)

- **utterance**: Please survey Prairie Field as a backup.
- **step**: ADD task survey @ Z-PRAIRIE (declares Z-PRAIRIE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A217 `D00883.t04` (test, turn 4)

- **utterance**: I want you to enter Route Ivory (also known as the ivory corridor).
- **step**: ADD task traverse @ R-IVORY (declares R-IVORY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A218 `D00883.t05` (test, turn 5)

- **utterance**: Make the ivory corridor the top priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the ivory corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A219 `D01093.t02` (test, turn 2)

- **utterance**: Please scan Reactor Building.
- **step**: ADD task survey @ S-REACTOR
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A220 `D01093.t04` (test, turn 4)

- **utterance**: I want you to enter Route Ivory (also known as the ivory corridor).
- **step**: ADD task traverse @ R-IVORY (declares R-IVORY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A221 `D00001.t02` (train, turn 2)

- **utterance**: Also, inspect South Bridge.
- **step**: ADD task inspect @ S-SOUTH
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A222 `D00085.t01` (train, turn 1)

- **utterance**: Log a new structure: Grain Silo.
- **step**: DECLARE entity S-GRAIN-SILO (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A223 `D00169.t01` (train, turn 1)

- **utterance**: Introduce East Depot as a new structure.
- **step**: DECLARE entity S-EAST (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A224 `D00211.t03` (train, turn 3)

- **utterance**: Check Sector 4 as backup.
- **step**: ADD task inspect @ Z-4 (declares Z-4) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A225 `D00211.t05` (train, turn 5)

- **utterance**: Make the red corridor the highest priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A226 `D00421.t04` (train, turn 4)

- **utterance**: Route Red (also known as the red corridor): enter.
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A227 `D00505.t02` (train, turn 2)

- **utterance**: Please scan Fuel Depot.
- **step**: ADD task survey @ S-FUEL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A228 `D00589.t02` (train, turn 2)

- **utterance**: I want you to check Stone Bridge.
- **step**: ADD task inspect @ S-STONE
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A229 `D00589.t05` (train, turn 5)

- **utterance**: Make the red corridor the highest priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A230 `D00631.t03` (train, turn 3)

- **utterance**: Search Plaza Sector as a backup.
- **step**: ADD task search @ Z-PLAZA (declares Z-PLAZA) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A231 `D00715.t03` (train, turn 3)

- **utterance**: Check Basin Field as backup.
- **step**: ADD task inspect @ Z-BASIN (declares Z-BASIN) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A232 `D00799.t01` (train, turn 1)

- **utterance**: There is a new structure called Water Plant.
- **step**: DECLARE entity S-WATER-PLANT (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A233 `D00841.t02` (train, turn 2)

- **utterance**: Also, check Clock Tower.
- **step**: ADD task inspect @ S-CLOCK
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A234 `D00841.t04` (train, turn 4)

- **utterance**: Route Red (also known as the red corridor): fly to.
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A235 `D00925.t04` (train, turn 4)

- **utterance**: Fly to Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A236 `D01009.t03` (train, turn 3)

- **utterance**: Monitor Zone G as backup.
- **step**: ADD task monitor @ Z-G (declares Z-G) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A237 `D01009.t05` (train, turn 5)

- **utterance**: Make the red corridor the highest priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A238 `D01051.t01` (train, turn 1)

- **utterance**: Create a new structure named Pump House.
- **step**: DECLARE entity S-PUMP-HOUSE (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A239 `D01219.t03` (train, turn 3)

- **utterance**: Watch Plaza Sector as backup.
- **step**: ADD task monitor @ Z-PLAZA (declares Z-PLAZA) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A240 `D01219.t04` (train, turn 4)

- **utterance**: Please fly to Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A241 `D00142.t01` (dev, turn 1)

- **utterance**: Also, survey Hillside Area.
- **step**: ADD task survey @ Z-HILLSIDE (declares Z-HILLSIDE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A242 `D00143.t01` (dev, turn 1)

- **utterance**: I want you to survey Zone Q.
- **step**: ADD task survey @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A243 `D00143.t04` (dev, turn 4)

- **utterance**: Start the Zone Q survey after the Ferry Terminal inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A244 `D00353.t01` (dev, turn 1)

- **utterance**: I want you to search Sector 22.
- **step**: ADD task search @ Z-22 (declares Z-22)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A245 `D00353.t04` (dev, turn 4)

- **utterance**: Start the Sector 22 search after the Chapel Tower inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A246 `D00353.t05` (dev, turn 5)

- **utterance**: Cancel the Sector 22 search.
- **step**: REMOVE T-1 (ref 'the Sector 22 search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A247 `D00562.t03` (dev, turn 3)

- **utterance**: Start the Radar Dome inspection after the Sector 27 inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A248 `D00562.t05` (dev, turn 5)

- **utterance**: Forget it, drop the Sector 27 inspection.
- **step**: REMOVE T-1 (ref 'the Sector 27 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A249 `D00563.t02` (dev, turn 2)

- **utterance**: Canal Lock: inspect.
- **step**: ADD task inspect @ S-CANAL-LOCK (declares S-CANAL-LOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A250 `D00772.t01` (dev, turn 1)

- **utterance**: Sector 21: scan.
- **step**: ADD task survey @ Z-21 (declares Z-21)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A251 `D00773.t03` (dev, turn 3)

- **utterance**: Start the Ferry Terminal inspection after the Lakeshore Field survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A252 `D00773.t04` (dev, turn 4)

- **utterance**: Start the Lakeshore Field survey after the Ferry Terminal inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A253 `D00773.t05` (dev, turn 5)

- **utterance**: Cancel the Lakeshore Field survey.
- **step**: REMOVE T-1 (ref 'the Lakeshore Field survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A254 `D00982.t01` (dev, turn 1)

- **utterance**: Also, search Sector 25.
- **step**: ADD task search @ Z-25 (declares Z-25)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A255 `D00982.t02` (dev, turn 2)

- **utterance**: Inspect Dairy Barn.
- **step**: ADD task inspect @ S-DAIRY-BARN (declares S-DAIRY-BARN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A256 `D00982.t04` (dev, turn 4)

- **utterance**: Do the Sector 25 search only after the Dairy Barn inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A257 `D00983.t01` (dev, turn 1)

- **utterance**: Also, scan Zone K (also known as sector kilo).
- **step**: ADD task survey @ Z-K (declares Z-K)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A258 `D00983.t04` (dev, turn 4)

- **utterance**: Do the Zone K survey only after the Weir Station inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A259 `D01193.t01` (dev, turn 1)

- **utterance**: Please inspect Hillside Area.
- **step**: ADD task inspect @ Z-HILLSIDE (declares Z-HILLSIDE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A260 `D01193.t02` (dev, turn 2)

- **utterance**: Also, check Lighthouse Tower.
- **step**: ADD task inspect @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A261 `D00058.t03` (test, turn 3)

- **utterance**: Do the Old Quarry inspection only once the Lagoon Area survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A262 `D00268.t01` (test, turn 1)

- **utterance**: Sector 35, examine it.
- **step**: ADD task inspect @ Z-35 (declares Z-35)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A263 `D00268.t03` (test, turn 3)

- **utterance**: Hold the Hilltop Hangar inspection until once the Sector 35 inspection is done.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A264 `D00268.t05` (test, turn 5)

- **utterance**: Let us scrap the Sector 35 inspection then.
- **step**: REMOVE T-1 (ref 'the Sector 35 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A265 `D00269.t01` (test, turn 1)

- **utterance**: Glacier Sector, patrol it.
- **step**: ADD task patrol @ Z-GLACIER (declares Z-GLACIER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A266 `D00478.t02` (test, turn 2)

- **utterance**: Next up, Bell Tower needs an inspection.
- **step**: ADD task inspect @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A267 `D00478.t05` (test, turn 5)

- **utterance**: We no longer need the Zone T monitoring; drop it.
- **step**: REMOVE T-1 (ref 'the Zone T monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A268 `D00479.t01` (test, turn 1)

- **utterance**: Also, survey Sector 31.
- **step**: ADD task survey @ Z-31 (declares Z-31)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A269 `D00479.t02` (test, turn 2)

- **utterance**: Please inspect Dam Tower.
- **step**: ADD task inspect @ S-DAM (declares S-DAM)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A270 `D00479.t04` (test, turn 4)

- **utterance**: Do the Sector 31 survey only after the Dam Tower inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A271 `D00689.t02` (test, turn 2)

- **utterance**: One more thing - inspect Cable Mast.
- **step**: ADD task inspect @ S-CABLE (declares S-CABLE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A272 `D00898.t01` (test, turn 1)

- **utterance**: One more thing - scan Zone Z.
- **step**: ADD task survey @ Z-Z (declares Z-Z)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A273 `D00898.t04` (test, turn 4)

- **utterance**: Sequence: the Reactor Building inspection, then the Zone Z survey after it.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A274 `D00898.t05` (test, turn 5)

- **utterance**: We no longer need the Zone Z survey; drop it.
- **step**: REMOVE T-1 (ref 'the Zone Z survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A275 `D00899.t01` (test, turn 1)

- **utterance**: Go ahead and monitor Zone Y.
- **step**: ADD task monitor @ Z-Y (declares Z-Y)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A276 `D00899.t02` (test, turn 2)

- **utterance**: Go ahead and inspect Tide Gate.
- **step**: ADD task inspect @ S-TIDE-GATE (declares S-TIDE-GATE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A277 `D00899.t03` (test, turn 3)

- **utterance**: Hold the Tide Gate inspection until after the Zone Y monitoring is done.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A278 `D00899.t04` (test, turn 4)

- **utterance**: Sequence: the Tide Gate inspection, then the Zone Y monitoring after it.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A279 `D01109.t02` (test, turn 2)

- **utterance**: Next up, Hilltop Hangar needs an inspection.
- **step**: ADD task inspect @ S-HILLTOP (declares S-HILLTOP)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A280 `D01109.t04` (test, turn 4)

- **utterance**: Sequence: the Hilltop Hangar inspection, then the Zone U survey after it.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A281 `D00016.t01` (train, turn 1)

- **utterance**: I want you to inspect Basin Field.
- **step**: ADD task inspect @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A282 `D00017.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Zone A search.
- **step**: REMOVE T-1 (ref 'the Zone A search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A283 `D00100.t03` (train, turn 3)

- **utterance**: Start the Pump House inspection after the Sector 2 survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A284 `D00101.t02` (train, turn 2)

- **utterance**: Please inspect East Depot.
- **step**: ADD task inspect @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A285 `D00310.t01` (train, turn 1)

- **utterance**: Scan Marsh Area.
- **step**: ADD task survey @ Z-MARSH (declares Z-MARSH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A286 `D00311.t04` (train, turn 4)

- **utterance**: Start the Zone J patrol after the South Bridge inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A287 `D00437.t02` (train, turn 2)

- **utterance**: Inspect Grain Silo.
- **step**: ADD task inspect @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A288 `D00521.t05` (train, turn 5)

- **utterance**: Forget it, drop the Zone G inspection.
- **step**: REMOVE T-1 (ref 'the Zone G inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A289 `D00604.t04` (train, turn 4)

- **utterance**: Do the Zone B patrol only after the Timber Warehouse inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A290 `D00731.t02` (train, turn 2)

- **utterance**: I want you to inspect Pump House.
- **step**: ADD task inspect @ S-PUMP-HOUSE (declares S-PUMP-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A291 `D00814.t05` (train, turn 5)

- **utterance**: Drop the Sector 6 survey.
- **step**: REMOVE T-1 (ref 'the Sector 6 survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A292 `D00815.t05` (train, turn 5)

- **utterance**: Drop the Zone D survey.
- **step**: REMOVE T-1 (ref 'the Zone D survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A293 `D00856.t05` (train, turn 5)

- **utterance**: Drop the Sector 3 patrol.
- **step**: REMOVE T-1 (ref 'the Sector 3 patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A294 `D00857.t02` (train, turn 2)

- **utterance**: Please check West Station.
- **step**: ADD task inspect @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A295 `D00941.t01` (train, turn 1)

- **utterance**: Zone B (also known as sector bravo): inspect.
- **step**: ADD task inspect @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A296 `D01024.t01` (train, turn 1)

- **utterance**: Monitor Sector 4.
- **step**: ADD task monitor @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A297 `D01024.t04` (train, turn 4)

- **utterance**: Do the Sector 4 monitoring only after the South Bridge inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A298 `D01066.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Quarry Field monitoring.
- **step**: REMOVE T-1 (ref 'the Quarry Field monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A299 `D01150.t03` (train, turn 3)

- **utterance**: Start the Clock Tower inspection after the Paddock Area monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A300 `D01235.t05` (train, turn 5)

- **utterance**: Cancel the Zone F inspection.
- **step**: REMOVE T-1 (ref 'the Zone F inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A301 `D00153.t02` (dev, turn 2)

- **utterance**: Coastal Hangar: check.
- **step**: ADD task inspect @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A302 `D00153.t08` (dev, turn 8)

- **utterance**: Zone K: fly to.
- **step**: ADD task traverse @ Z-K
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A303 `D00156.t04` (dev, turn 4)

- **utterance**: Avoid Zone R.
- **step**: ADD constraint avoid_zone @ Z-R
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A304 `D00156.t12` (dev, turn 12)

- **utterance**: I want you to hold Waypoint November.
- **step**: ADD task hold @ W-NOVEMBER (declares W-NOVEMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A305 `D00156.t13` (dev, turn 13)

- **utterance**: Actually, make it the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A306 `D00363.t09` (dev, turn 9)

- **utterance**: Override that restriction and fly to Heath Area for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-HEATH window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A307 `D00364.t02` (dev, turn 2)

- **utterance**: Also, search Ore Warehouse.
- **step**: ADD task search @ S-ORE (declares S-ORE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A308 `D00366.t03` (dev, turn 3)

- **utterance**: Actually, make it the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A309 `D00366.t07` (dev, turn 7)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A310 `D00366.t11` (dev, turn 11)

- **utterance**: Make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A311 `D00573.t06` (dev, turn 6)

- **utterance**: Move the Ferry Terminal patrol to Sector 23.
- **step**: MODIFY T-2 target -> Z-23 (ref 'the Ferry Terminal patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A312 `D00576.t01` (dev, turn 1)

- **utterance**: Make Zone R the top priority - inspect it.
- **step**: ADD task inspect @ Z-R (declares Z-R) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A313 `D00576.t12` (dev, turn 12)

- **utterance**: I want you to hold Waypoint Quebec.
- **step**: ADD task hold @ W-QUEBEC (declares W-QUEBEC)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A314 `D00783.t06` (dev, turn 6)

- **utterance**: On second thought, move the Tram Depot patrol to Hillside Area.
- **step**: MODIFY T-2 target -> Z-HILLSIDE (ref 'the Tram Depot patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A315 `D00786.t09` (dev, turn 9)

- **utterance**: Override that restriction and enter Gully Area for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-GULLY window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A316 `D00786.t11` (dev, turn 11)

- **utterance**: Make the other one the lowest priority now.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A317 `D00993.t06` (dev, turn 6)

- **utterance**: On second thought, move the River Bridge survey to Sector 25.
- **step**: MODIFY T-2 target -> Z-25 (ref 'the River Bridge survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A318 `D00995.t10` (dev, turn 10)

- **utterance**: Forget it, cancel the Zone N monitoring.
- **step**: REMOVE T-1 (ref 'the Zone N monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A319 `D01203.t11` (dev, turn 11)

- **utterance**: Make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A320 `D01206.t13` (dev, turn 13)

- **utterance**: Make that the lowest priority now.
- **step**: MODIFY T-5 rank=last (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A321 `D00069.t10` (test, turn 10)

- **utterance**: Please scrap the Zone U patrol entirely.
- **step**: REMOVE T-1 (ref 'the Zone U patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A322 `D00069.t12` (test, turn 12)

- **utterance**: Waypoint Sierra, loiter it.
- **step**: ADD task hold @ W-SIERRA (declares W-SIERRA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_long_context', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A323 `D00070.t08` (test, turn 8)

- **utterance**: Also, enter Zone V.
- **step**: ADD task traverse @ Z-V
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A324 `D00070.t09` (test, turn 9)

- **utterance**: Override that restriction; enter Zone V for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-V window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=['hard_long_context']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A325 `D00072.t03` (test, turn 3)

- **utterance**: Set it the main target.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A326 `D00279.t07` (test, turn 7)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A327 `D00279.t08` (test, turn 8)

- **utterance**: Enter Zone S.
- **step**: ADD task traverse @ Z-S
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A328 `D00280.t04` (test, turn 4)

- **utterance**: Important: do not enter Zone Z.
- **step**: ADD constraint avoid_zone @ Z-Z
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A329 `D00281.t02` (test, turn 2)

- **utterance**: Next up, Reactor Building needs a survey.
- **step**: ADD task survey @ S-REACTOR (declares S-REACTOR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A330 `D00489.t02` (test, turn 2)

- **utterance**: Go ahead and check Bell Tower.
- **step**: ADD task inspect @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A331 `D00491.t02` (test, turn 2)

- **utterance**: Hilltop Hangar, scan it.
- **step**: ADD task survey @ S-HILLTOP (declares S-HILLTOP)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A332 `D00491.t03` (test, turn 3)

- **utterance**: Actually, make that one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A333 `D00491.t11` (test, turn 11)

- **utterance**: Make the other one the lowest priority now.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=['hard_priority', 'hard_long_context']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A334 `D00491.t13` (test, turn 13)

- **utterance**: Actually, make that one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=['hard_priority', 'hard_long_context']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A335 `D00699.t06` (test, turn 6)

- **utterance**: On second thought, move the Mine Depot survey to Sector 32 (also known as the thirty-two).
- **step**: MODIFY T-2 target -> Z-32 (ref 'the Mine Depot survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A336 `D00700.t09` (test, turn 9)

- **utterance**: Lift that restriction; proceed to Zone U for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-U window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A337 `D00701.t06` (test, turn 6)

- **utterance**: Relocate the Reactor Building survey to Sector 33.
- **step**: MODIFY T-2 target -> Z-33 (ref 'the Reactor Building survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A338 `D00910.t11` (test, turn 11)

- **utterance**: Actually, mark the other one the last priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_priority', 'hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A339 `D01119.t07` (test, turn 7)

- **utterance**: Copy, carry on. Stand by.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A340 `D01120.t13` (test, turn 13)

- **utterance**: Make that the lowest priority now.
- **step**: MODIFY T-5 rank=last (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=['hard_priority', 'hard_long_context']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A341 `D00030.t05` (train, turn 5)

- **utterance**: Please enter Route Pink as a backup.
- **step**: ADD task traverse @ R-PINK (declares R-PINK) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A342 `D00239.t01` (train, turn 1)

- **utterance**: Make Vineyard Area the highest priority - patrol it.
- **step**: ADD task patrol @ Z-VINEYARD (declares Z-VINEYARD) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A343 `D00532.t05` (train, turn 5)

- **utterance**: Also, fly to Birch Path as backup.
- **step**: ADD task traverse @ R-BIRCH (declares R-BIRCH) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A344 `D00617.t04` (train, turn 4)

- **utterance**: Avoid Zone D.
- **step**: ADD constraint avoid_zone @ Z-D
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A345 `D00657.t02` (train, turn 2)

- **utterance**: West Station: survey.
- **step**: ADD task survey @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A346 `D00659.t13` (train, turn 13)

- **utterance**: Actually, make that the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A347 `D00743.t05` (train, turn 5)

- **utterance**: Also, enter Route Blue (also known as the blue corridor) as backup.
- **step**: ADD task traverse @ R-BLUE (declares R-BLUE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A348 `D00825.t10` (train, turn 10)

- **utterance**: Drop the Meadow Area survey.
- **step**: REMOVE T-1 (ref 'the Meadow Area survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A349 `D00828.t12` (train, turn 12)

- **utterance**: Hover Waypoint Five.
- **step**: ADD task hold @ W-FIVE (declares W-FIVE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A350 `D00869.t06` (train, turn 6)

- **utterance**: On second thought, move the Wind Turbine monitoring to Orchard Field.
- **step**: MODIFY T-2 target -> Z-ORCHARD (ref 'the Wind Turbine monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A351 `D00869.t10` (train, turn 10)

- **utterance**: Cancel the Sector 5 inspection.
- **step**: REMOVE T-1 (ref 'the Sector 5 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A352 `D00870.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Zone B for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-B window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A353 `D00954.t04` (train, turn 4)

- **utterance**: Important: do not enter Sector 3.
- **step**: ADD constraint avoid_zone @ Z-3
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A354 `D01035.t02` (train, turn 2)

- **utterance**: I want you to monitor Pump House.
- **step**: ADD task monitor @ S-PUMP-HOUSE (declares S-PUMP-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A355 `D01038.t01` (train, turn 1)

- **utterance**: Put the Basin Field monitoring first.
- **step**: ADD task monitor @ Z-BASIN (declares Z-BASIN) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A356 `D01163.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Sector 5 for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-5 window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A357 `D01163.t12` (train, turn 12)

- **utterance**: Waypoint Three: hover.
- **step**: ADD task hold @ W-THREE (declares W-THREE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A358 `D01245.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Orchard Field for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-ORCHARD window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A359 `D01248.t02` (train, turn 2)

- **utterance**: Also, watch Fuel Depot.
- **step**: ADD task monitor @ S-FUEL (declares S-FUEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A360 `D01248.t09` (train, turn 9)

- **utterance**: Override that restriction; fly to Zone H for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-H window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A361 `D00162.t02` (dev, turn 2)

- **utterance**: Make River Bridge the secondary target - scan it.
- **step**: ADD task survey @ S-RIVER (declares S-RIVER) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A362 `D00162.t03` (dev, turn 3)

- **utterance**: I want you to search Sector 24.
- **step**: ADD task search @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A363 `D00162.t06` (dev, turn 6)

- **utterance**: Actually, make the Sector 23 survey the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Sector 23 survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A364 `D00163.t05` (dev, turn 5)

- **utterance**: Make the Hillside Area survey priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Hillside Area survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A365 `D00372.t06` (dev, turn 6)

- **utterance**: Make the Reservoir Field patrol the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Reservoir Field patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A366 `D00373.t02` (dev, turn 2)

- **utterance**: Watch Tram Depot and put it second.
- **step**: ADD task monitor @ S-TRAM (declares S-TRAM) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A367 `D00373.t04` (dev, turn 4)

- **utterance**: Actually, make it priority 2.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A368 `D00373.t06` (dev, turn 6)

- **utterance**: Make the Sector 22 monitoring the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Sector 22 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A369 `D00582.t03` (dev, turn 3)

- **utterance**: Also, watch Terrace Sector.
- **step**: ADD task monitor @ Z-TERRACE (declares Z-TERRACE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A370 `D00583.t05` (dev, turn 5)

- **utterance**: Make the Zone L monitoring priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone L monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A371 `D00792.t02` (dev, turn 2)

- **utterance**: Second priority: scan River Bridge.
- **step**: ADD task survey @ S-RIVER (declares S-RIVER) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A372 `D00792.t04` (dev, turn 4)

- **utterance**: Make that priority level 2 now.
- **step**: MODIFY T-3 level=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A373 `D00793.t01` (dev, turn 1)

- **utterance**: Patrol Sector 21 and put it first.
- **step**: ADD task patrol @ Z-21 (declares Z-21) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A374 `D00793.t02` (dev, turn 2)

- **utterance**: Inspect Beacon Mast; treat it as second priority.
- **step**: ADD task inspect @ S-BEACON (declares S-BEACON) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A375 `D00793.t04` (dev, turn 4)

- **utterance**: Actually, make this one priority 2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A376 `D01002.t01` (dev, turn 1)

- **utterance**: Put the Sector 26 search first.
- **step**: ADD task search @ Z-26 (declares Z-26) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A377 `D01002.t02` (dev, turn 2)

- **utterance**: Watch Ferry Terminal and put it second.
- **step**: ADD task monitor @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A378 `D01002.t03` (dev, turn 3)

- **utterance**: Please watch Zone O.
- **step**: ADD task monitor @ Z-O (declares Z-O)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A379 `D01003.t02` (dev, turn 2)

- **utterance**: Watch Ridge Station and put it second.
- **step**: ADD task monitor @ S-RIDGE (declares S-RIDGE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A380 `D01213.t02` (dev, turn 2)

- **utterance**: Make Beacon Mast second priority - inspect it.
- **step**: ADD task inspect @ S-BEACON (declares S-BEACON) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A381 `D00078.t04` (test, turn 4)

- **utterance**: Make that priority level 2 now.
- **step**: MODIFY T-3 level=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A382 `D00078.t05` (test, turn 5)

- **utterance**: Actually, make the Zone T patrol priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone T patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A383 `D00079.t06` (test, turn 6)

- **utterance**: Make the Sector 33 search the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Sector 33 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A384 `D00288.t03` (test, turn 3)

- **utterance**: Glacier Sector, circle it.
- **step**: ADD task patrol @ Z-GLACIER (declares Z-GLACIER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A385 `D00288.t05` (test, turn 5)

- **utterance**: Set the Glacier Sector patrol priority level 3.
- **step**: MODIFY T-3 level=3 (ref 'the Glacier Sector patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A386 `D00289.t02` (test, turn 2)

- **utterance**: Put the Customs House inspection second.
- **step**: ADD task inspect @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A387 `D00289.t04` (test, turn 4)

- **utterance**: Make this one priority 2 now.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A388 `D00498.t02` (test, turn 2)

- **utterance**: New task: map Sea Bridge, second.
- **step**: ADD task survey @ S-SEA (declares S-SEA) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A389 `D00499.t01` (test, turn 1)

- **utterance**: Sector 32 (also known as the thirty-two) goes first - examine it.
- **step**: ADD task inspect @ Z-32 (declares Z-32) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A390 `D00499.t04` (test, turn 4)

- **utterance**: Set this one p2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A391 `D00708.t02` (test, turn 2)

- **utterance**: The next priority: look for Salt Works.
- **step**: ADD task search @ S-SALT-WORKS (declares S-SALT-WORKS) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A392 `D00709.t05` (test, turn 5)

- **utterance**: Set the Zone U patrol priority level 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone U patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A393 `D00918.t03` (test, turn 3)

- **utterance**: One more thing - search Delta Field.
- **step**: ADD task search @ Z-DELTA (declares Z-DELTA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A394 `D00919.t01` (test, turn 1)

- **utterance**: Survey Relay Area; that one is the top priority.
- **step**: ADD task survey @ Z-RELAY (declares Z-RELAY) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A395 `D00919.t06` (test, turn 6)

- **utterance**: Actually, make the Relay Area survey the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Relay Area survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A396 `D01128.t01` (test, turn 1)

- **utterance**: Search Sector 36 and rank it first.
- **step**: ADD task search @ Z-36 (declares Z-36) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A397 `D01128.t02` (test, turn 2)

- **utterance**: Inspect Customs House and rank it second.
- **step**: ADD task inspect @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A398 `D01129.t04` (test, turn 4)

- **utterance**: Actually, set this one p2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A399 `D01129.t05` (test, turn 5)

- **utterance**: Set the Sector 37 search priority level 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Sector 37 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A400 `D01129.t06` (test, turn 6)

- **utterance**: Set the Zone Z patrol the last priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone Z patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A401 `D00037.t04` (train, turn 4)

- **utterance**: Actually, make that one priority 2.
- **step**: MODIFY T-3 level=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A402 `D00204.t02` (train, turn 2)

- **utterance**: Check Brick Hangar and make it the secondary target.
- **step**: ADD task inspect @ S-BRICK (declares S-BRICK) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A403 `D00204.t04` (train, turn 4)

- **utterance**: Actually, make that priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A404 `D00204.t06` (train, turn 6)

- **utterance**: Actually, make the Zone B monitoring the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone B monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A405 `D00205.t02` (train, turn 2)

- **utterance**: Survey Wind Turbine and make it the secondary target.
- **step**: ADD task survey @ S-WIND-TURBINE (declares S-WIND-TURBINE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A406 `D00456.t05` (train, turn 5)

- **utterance**: Make the Sector 6 survey priority 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Sector 6 survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A407 `D00456.t06` (train, turn 6)

- **utterance**: Make the Sector 2 monitoring the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Sector 2 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A408 `D00540.t03` (train, turn 3)

- **utterance**: Please watch Basin Field.
- **step**: ADD task monitor @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A409 `D00540.t04` (train, turn 4)

- **utterance**: Make it priority level 2 now.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A410 `D00625.t05` (train, turn 5)

- **utterance**: Actually, make the Zone H monitoring priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone H monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A411 `D00666.t02` (train, turn 2)

- **utterance**: Watch Old Mill and make it second priority.
- **step**: ADD task monitor @ S-OLD-MILL (declares S-OLD-MILL) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A412 `D00750.t02` (train, turn 2)

- **utterance**: Patrol Brick Hangar and put it second.
- **step**: ADD task patrol @ S-BRICK (declares S-BRICK) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A413 `D00750.t03` (train, turn 3)

- **utterance**: Also, search Sector 5.
- **step**: ADD task search @ Z-5 (declares Z-5)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A414 `D00750.t04` (train, turn 4)

- **utterance**: Make that priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A415 `D00751.t02` (train, turn 2)

- **utterance**: Make Clock Tower the secondary target - watch it.
- **step**: ADD task monitor @ S-CLOCK (declares S-CLOCK) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A416 `D00835.t06` (train, turn 6)

- **utterance**: Actually, make the Zone A monitoring the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone A monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A417 `D01045.t06` (train, turn 6)

- **utterance**: Make the Zone C monitoring the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone C monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A418 `D01254.t01` (train, turn 1)

- **utterance**: Search Zone F; treat it as the top priority.
- **step**: ADD task search @ Z-F (declares Z-F) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A419 `D01254.t04` (train, turn 4)

- **utterance**: Make this one priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A420 `D01255.t06` (train, turn 6)

- **utterance**: Make the Meadow Area search the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Meadow Area search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A421 `D00140.t02` (dev, turn 2)

- **utterance**: Please monitor Quarry Depot.
- **step**: ADD task monitor @ S-QUARRY (declares S-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A422 `D00141.t01` (dev, turn 1)

- **utterance**: Watch Terrace Sector; treat it as the top priority.
- **step**: ADD task monitor @ Z-TERRACE (declares Z-TERRACE) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A423 `D00141.t02` (dev, turn 2)

- **utterance**: I want you to search Dairy Barn.
- **step**: ADD task search @ S-DAIRY-BARN (declares S-DAIRY-BARN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A424 `D00141.t04` (dev, turn 4)

- **utterance**: Actually, make the Dairy Barn search the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the Dairy Barn search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A425 `D00141.t05` (dev, turn 5)

- **utterance**: Make that one second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A426 `D00141.t06` (dev, turn 6)

- **utterance**: Actually, make the Bluff Sector inspection the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Bluff Sector inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A427 `D00350.t06` (dev, turn 6)

- **utterance**: Actually, make the Zone R patrol the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone R patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A428 `D00351.t01` (dev, turn 1)

- **utterance**: Watch Reservoir Field; treat it as the top priority.
- **step**: ADD task monitor @ Z-RESERVOIR (declares Z-RESERVOIR) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A429 `D00351.t05` (dev, turn 5)

- **utterance**: Actually, make that one the secondary target.
- **step**: MODIFY T-2 rank=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A430 `D00560.t01` (dev, turn 1)

- **utterance**: Put the Moor Field inspection first.
- **step**: ADD task inspect @ Z-MOOR (declares Z-MOOR) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A431 `D00561.t03` (dev, turn 3)

- **utterance**: The top priority: scan Sector 28.
- **step**: ADD task survey @ Z-28 (declares Z-28) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A432 `D00770.t01` (dev, turn 1)

- **utterance**: Make Sector 25 the top priority - scan it.
- **step**: ADD task survey @ Z-25 (declares Z-25) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A433 `D00770.t07` (dev, turn 7)

- **utterance**: Make the Sector 25 survey priority level 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Sector 25 survey')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A434 `D00771.t01` (dev, turn 1)

- **utterance**: Patrol Sector 27 and make it the top priority.
- **step**: ADD task patrol @ Z-27 (declares Z-27) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A435 `D00771.t02` (dev, turn 2)

- **utterance**: I want you to scan Radar Dome.
- **step**: ADD task survey @ S-RADAR-DOME (declares S-RADAR-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A436 `D00980.t02` (dev, turn 2)

- **utterance**: Beacon Mast: scan.
- **step**: ADD task survey @ S-BEACON (declares S-BEACON)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A437 `D00980.t07` (dev, turn 7)

- **utterance**: Actually, make the Reservoir Field monitoring priority 2.
- **step**: MODIFY T-1 level=2 (ref 'the Reservoir Field monitoring')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A438 `D00981.t04` (dev, turn 4)

- **utterance**: Make the Ferry Terminal monitoring the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the Ferry Terminal monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A439 `D01190.t03` (dev, turn 3)

- **utterance**: Watch Lakeshore Field and put it first.
- **step**: ADD task monitor @ Z-LAKESHORE (declares Z-LAKESHORE) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A440 `D01191.t04` (dev, turn 4)

- **utterance**: Make the Lighthouse Tower monitoring the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Lighthouse Tower monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A441 `D00056.t04` (test, turn 4)

- **utterance**: Set the Hilltop Hangar monitoring number one now.
- **step**: MODIFY T-2 rank=1 (ref 'the Hilltop Hangar monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A442 `D00057.t02` (test, turn 2)

- **utterance**: Customs House: take a look at.
- **step**: ADD task inspect @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A443 `D00057.t04` (test, turn 4)

- **utterance**: Actually, set the Customs House inspection number one.
- **step**: MODIFY T-2 rank=1 (ref 'the Customs House inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A444 `D00266.t01` (test, turn 1)

- **utterance**: Survey Crater Sector and rank it first.
- **step**: ADD task survey @ Z-CRATER (declares Z-CRATER) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A445 `D00266.t02` (test, turn 2)

- **utterance**: Next up, Customs House needs a survey.
- **step**: ADD task survey @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A446 `D00267.t01` (test, turn 1)

- **utterance**: Circle Relay Area and make it the main target.
- **step**: ADD task patrol @ Z-RELAY (declares Z-RELAY) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A447 `D00267.t04` (test, turn 4)

- **utterance**: Actually, mark the Salt Works patrol the main target.
- **step**: MODIFY T-2 rank=1 (ref 'the Salt Works patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A448 `D00267.t05` (test, turn 5)

- **utterance**: Actually, mark that one the next priority.
- **step**: MODIFY T-2 rank=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A449 `D00267.t07` (test, turn 7)

- **utterance**: Mark the Relay Area patrol p2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Relay Area patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A450 `D00476.t01` (test, turn 1)

- **utterance**: Make Sector 36 the top priority - watch it.
- **step**: ADD task monitor @ Z-36 (declares Z-36) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A451 `D00476.t06` (test, turn 6)

- **utterance**: Make the Zone Y search the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Zone Y search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A452 `D00686.t04` (test, turn 4)

- **utterance**: Actually, mark the Tide Gate inspection number one.
- **step**: MODIFY T-2 rank=1 (ref 'the Tide Gate inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A453 `D00686.t06` (test, turn 6)

- **utterance**: Set the Zone S monitoring the last priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Zone S monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A454 `D00687.t06` (test, turn 6)

- **utterance**: Set the Sector 35 survey the last priority.
- **step**: MODIFY T-3 rank=last (ref 'the Sector 35 survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A455 `D00687.t07` (test, turn 7)

- **utterance**: Actually, mark the Zone T inspection p2.
- **step**: MODIFY T-1 level=2 (ref 'the Zone T inspection')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A456 `D00896.t02` (test, turn 2)

- **utterance**: I want you to circle Reactor Building.
- **step**: ADD task patrol @ S-REACTOR (declares S-REACTOR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A457 `D00897.t01` (test, turn 1)

- **utterance**: The highest priority: survey Zone T.
- **step**: ADD task survey @ Z-T (declares Z-T) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A458 `D00897.t05` (test, turn 5)

- **utterance**: Actually, make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A459 `D01106.t05` (test, turn 5)

- **utterance**: Mark that one the next priority now.
- **step**: MODIFY T-2 rank=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A460 `D01107.t07` (test, turn 7)

- **utterance**: Actually, set the Delta Field survey p2.
- **step**: MODIFY T-1 level=2 (ref 'the Delta Field survey')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A461 `D00015.t04` (train, turn 4)

- **utterance**: Actually, make the Water Plant survey the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the Water Plant survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A462 `D00099.t06` (train, turn 6)

- **utterance**: Make the Basin Field monitoring the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Basin Field monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A463 `D00183.t03` (train, turn 3)

- **utterance**: Monitor Sector 1 and make it the top priority.
- **step**: ADD task monitor @ Z-1 (declares Z-1) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A464 `D00183.t04` (train, turn 4)

- **utterance**: Make the Wind Turbine monitoring the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Wind Turbine monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A465 `D00225.t02` (train, turn 2)

- **utterance**: Please search Clock Tower.
- **step**: ADD task search @ S-CLOCK (declares S-CLOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A466 `D00225.t05` (train, turn 5)

- **utterance**: Actually, make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A467 `D00225.t07` (train, turn 7)

- **utterance**: Make the Zone D survey priority 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone D survey')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A468 `D00309.t03` (train, turn 3)

- **utterance**: The highest priority: inspect Paddock Area.
- **step**: ADD task inspect @ Z-PADDOCK (declares Z-PADDOCK) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A469 `D00435.t02` (train, turn 2)

- **utterance**: Please monitor Rail Yard.
- **step**: ADD task monitor @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A470 `D00435.t06` (train, turn 6)

- **utterance**: Make the Zone G inspection the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone G inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A471 `D00518.t04` (train, turn 4)

- **utterance**: Actually, make the West Station search the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the West Station search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A472 `D00602.t06` (train, turn 6)

- **utterance**: Actually, make the Zone H inspection the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone H inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A473 `D00645.t07` (train, turn 7)

- **utterance**: Actually, make the Vineyard Area survey priority 2.
- **step**: MODIFY T-1 level=2 (ref 'the Vineyard Area survey')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A474 `D00729.t06` (train, turn 6)

- **utterance**: Make the Zone H monitoring the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Zone H monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A475 `D00812.t06` (train, turn 6)

- **utterance**: Make the Zone C survey the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone C survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A476 `D00813.t04` (train, turn 4)

- **utterance**: Make the Fuel Depot monitoring the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Fuel Depot monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A477 `D01023.t02` (train, turn 2)

- **utterance**: I want you to watch North Tower (also known as the tower).
- **step**: ADD task monitor @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A478 `D01064.t02` (train, turn 2)

- **utterance**: West Station: search.
- **step**: ADD task search @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A479 `D01232.t05` (train, turn 5)

- **utterance**: Make it second priority.
- **step**: MODIFY T-2 rank=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A480 `D01233.t07` (train, turn 7)

- **utterance**: Actually, make the Zone G inspection priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Zone G inspection')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A481 `D00144.t01` (dev, turn 1)

- **utterance**: Please patrol Sector 22.
- **step**: ADD task patrol @ Z-22 (declares Z-22) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A482 `D00144.t02` (dev, turn 2)

- **utterance**: Use UAV-7 (camera and thermal) for the Sector 22 patrol.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A483 `D00354.t02` (dev, turn 2)

- **utterance**: Assign UAV-7 with camera and thermal to the Terrace Sector monitoring.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A484 `D00354.t03` (dev, turn 3)

- **utterance**: Use UAV-8 (camera) for this one.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A485 `D00355.t01` (dev, turn 1)

- **utterance**: Please survey Zone R.
- **step**: ADD task survey @ Z-R (declares Z-R) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A486 `D00355.t03` (dev, turn 3)

- **utterance**: Assign UAV-8 with camera to that.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A487 `D00565.t01` (dev, turn 1)

- **utterance**: Also, watch Lakeshore Field.
- **step**: ADD task monitor @ Z-LAKESHORE (declares Z-LAKESHORE) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A488 `D00565.t02` (dev, turn 2)

- **utterance**: Use UAV-7 (camera and thermal) for the Lakeshore Field monitoring.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A489 `D00774.t02` (dev, turn 2)

- **utterance**: Assign UAV-7 with camera and thermal to the Sector 21 survey.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A490 `D00774.t03` (dev, turn 3)

- **utterance**: Assign UAV-8 with camera to this one.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A491 `D00774.t04` (dev, turn 4)

- **utterance**: Please search Lighthouse Tower.
- **step**: ADD task search @ S-LIGHTHOUSE (declares S-LIGHTHOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A492 `D00775.t04` (dev, turn 4)

- **utterance**: Search Weir Station.
- **step**: ADD task search @ S-WEIR (declares S-WEIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A493 `D00984.t02` (dev, turn 2)

- **utterance**: Use UAV-7 (camera and thermal) for the Zone N inspection.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A494 `D00984.t03` (dev, turn 3)

- **utterance**: Assign UAV-8 with camera to this one.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A495 `D00985.t01` (dev, turn 1)

- **utterance**: I want you to watch Zone N.
- **step**: ADD task monitor @ Z-N (declares Z-N) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A496 `D00985.t03` (dev, turn 3)

- **utterance**: Assign UAV-8 with camera to that.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A497 `D00985.t04` (dev, turn 4)

- **utterance**: Also, scan Ore Warehouse.
- **step**: ADD task survey @ S-ORE (declares S-ORE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A498 `D01194.t01` (dev, turn 1)

- **utterance**: Heath Area: check.
- **step**: ADD task inspect @ Z-HEATH (declares Z-HEATH) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A499 `D01194.t04` (dev, turn 4)

- **utterance**: Please watch Tram Depot.
- **step**: ADD task monitor @ S-TRAM (declares S-TRAM)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A500 `D01195.t04` (dev, turn 4)

- **utterance**: I want you to monitor Ridge Station.
- **step**: ADD task monitor @ S-RIDGE (declares S-RIDGE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A501 `D00060.t01` (test, turn 1)

- **utterance**: Inspect Sector 35.
- **step**: ADD task inspect @ Z-35 (declares Z-35) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A502 `D00060.t03` (test, turn 3)

- **utterance**: Assign UAV-12 with camera to it.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A503 `D00061.t01` (test, turn 1)

- **utterance**: One more thing - monitor Sector 33.
- **step**: ADD task monitor @ Z-33 (declares Z-33) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A504 `D00061.t02` (test, turn 2)

- **utterance**: Give the Sector 33 monitoring to UAV-11; it has camera and thermal.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A505 `D00270.t01` (test, turn 1)

- **utterance**: One more thing - examine Relay Area.
- **step**: ADD task inspect @ Z-RELAY (declares Z-RELAY) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A506 `D00270.t02` (test, turn 2)

- **utterance**: Give the Relay Area inspection to UAV-11; it has camera and thermal.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A507 `D00271.t03` (test, turn 3)

- **utterance**: Assign UAV-12 with camera to that one.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A508 `D00480.t01` (test, turn 1)

- **utterance**: I want you to observe Sector 35.
- **step**: ADD task monitor @ Z-35 (declares Z-35) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A509 `D00480.t03` (test, turn 3)

- **utterance**: Use UAV-12 (camera) for this one.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A510 `D00690.t01` (test, turn 1)

- **utterance**: Also, examine Sector 33.
- **step**: ADD task inspect @ Z-33 (declares Z-33) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A511 `D00691.t03` (test, turn 3)

- **utterance**: Give it to UAV-12; it has camera.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A512 `D00900.t02` (test, turn 2)

- **utterance**: Assign UAV-11 with camera and thermal to the Glacier Sector monitoring.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A513 `D00900.t04` (test, turn 4)

- **utterance**: Please look for Bell Tower.
- **step**: ADD task search @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A514 `D00901.t02` (test, turn 2)

- **utterance**: Assign UAV-11 with camera and thermal to the Zone V monitoring.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A515 `D00901.t03` (test, turn 3)

- **utterance**: Use UAV-12 (camera) for it.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A516 `D01110.t03` (test, turn 3)

- **utterance**: Give that one to UAV-12; it has camera.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A517 `D01110.t04` (test, turn 4)

- **utterance**: Old Quarry (also known as the pit), take a look at it.
- **step**: ADD task inspect @ S-OLD-QUARRY (declares S-OLD-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A518 `D01111.t01` (test, turn 1)

- **utterance**: Go ahead and scan Sector 31.
- **step**: ADD task survey @ Z-31 (declares Z-31) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A519 `D01111.t03` (test, turn 3)

- **utterance**: Give that one to UAV-12; it has camera.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A520 `D01111.t04` (test, turn 4)

- **utterance**: Cliff Station, inspect it.
- **step**: ADD task inspect @ S-CLIFF (declares S-CLIFF)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A521 `D00102.t01` (train, turn 1)

- **utterance**: Also, scan Plaza Sector.
- **step**: ADD task survey @ Z-PLAZA (declares Z-PLAZA) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A522 `D00186.t04` (train, turn 4)

- **utterance**: I want you to monitor East Depot.
- **step**: ADD task monitor @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A523 `D00187.t04` (train, turn 4)

- **utterance**: Patrol Pump House.
- **step**: ADD task patrol @ S-PUMP-HOUSE (declares S-PUMP-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A524 `D00313.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for this one.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A525 `D00396.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Zone F survey.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A526 `D00439.t01` (train, turn 1)

- **utterance**: Zone A (also known as sector alpha): monitor.
- **step**: ADD task monitor @ Z-A (declares Z-A) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A527 `D00648.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for that.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A528 `D00733.t01` (train, turn 1)

- **utterance**: Also, search Sector 2.
- **step**: ADD task search @ Z-2 (declares Z-2) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A529 `D00817.t04` (train, turn 4)

- **utterance**: Please check Timber Warehouse.
- **step**: ADD task inspect @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A530 `D00858.t02` (train, turn 2)

- **utterance**: Assign UAV-1 with camera and thermal to the Zone C survey.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A531 `D00942.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for this one.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A532 `D00943.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Sector 4 monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A533 `D01026.t03` (train, turn 3)

- **utterance**: Assign UAV-2 with camera to that one.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A534 `D01027.t02` (train, turn 2)

- **utterance**: Assign UAV-1 with camera and thermal to the Zone C monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A535 `D01068.t04` (train, turn 4)

- **utterance**: South Bridge: check.
- **step**: ADD task inspect @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A536 `D01152.t01` (train, turn 1)

- **utterance**: I want you to watch Vineyard Area.
- **step**: ADD task monitor @ Z-VINEYARD (declares Z-VINEYARD) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A537 `D01152.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Vineyard Area monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A538 `D01153.t01` (train, turn 1)

- **utterance**: Orchard Field: watch.
- **step**: ADD task monitor @ Z-ORCHARD (declares Z-ORCHARD) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A539 `D01153.t04` (train, turn 4)

- **utterance**: Grain Silo: patrol.
- **step**: ADD task patrol @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A540 `D01236.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Vineyard Area patrol.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A541 `D00146.t01` (dev, turn 1)

- **utterance**: Also, survey Sector 27.
- **step**: ADD task survey @ Z-27 (declares Z-27)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A542 `D00146.t02` (dev, turn 2)

- **utterance**: There is a new zone called Zone Q.
- **step**: DECLARE entity Z-Q (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A543 `D00146.t05` (dev, turn 5)

- **utterance**: Search Ore Warehouse.
- **step**: ADD task search @ S-ORE (declares S-ORE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A544 `D00356.t02` (dev, turn 2)

- **utterance**: Add a new zone called Gully Area.
- **step**: DECLARE entity Z-GULLY (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A545 `D00356.t05` (dev, turn 5)

- **utterance**: I want you to patrol Chapel Tower.
- **step**: ADD task patrol @ S-CHAPEL (declares S-CHAPEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A546 `D00357.t02` (dev, turn 2)

- **utterance**: Introduce Terrace Sector as a new zone.
- **step**: DECLARE entity Z-TERRACE (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A547 `D00357.t05` (dev, turn 5)

- **utterance**: Scan Canal Lock.
- **step**: ADD task survey @ S-CANAL-LOCK (declares S-CANAL-LOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A548 `D00566.t02` (dev, turn 2)

- **utterance**: Add a new zone called Sector 27.
- **step**: DECLARE entity Z-27 (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A549 `D00566.t05` (dev, turn 5)

- **utterance**: I want you to monitor Beacon Mast.
- **step**: ADD task monitor @ S-BEACON (declares S-BEACON)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A550 `D00776.t02` (dev, turn 2)

- **utterance**: There is a new zone called Bluff Sector.
- **step**: DECLARE entity Z-BLUFF (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A551 `D00776.t03` (dev, turn 3)

- **utterance**: Sector 26 is inside Bluff Sector.
- **step**: ADD relation Z-26 inside Z-BLUFF
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A552 `D00777.t02` (dev, turn 2)

- **utterance**: Introduce Sector 24 as a new zone.
- **step**: DECLARE entity Z-24 (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A553 `D00777.t03` (dev, turn 3)

- **utterance**: Sector 23 is inside Sector 24.
- **step**: ADD relation Z-23 inside Z-24
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A554 `D00777.t04` (dev, turn 4)

- **utterance**: Do not enter Sector 24.
- **step**: ADD constraint avoid_zone @ Z-24
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A555 `D00986.t03` (dev, turn 3)

- **utterance**: Sector 21 is inside Lakeshore Field.
- **step**: ADD relation Z-21 inside Z-LAKESHORE
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A556 `D00986.t05` (dev, turn 5)

- **utterance**: Search Weir Station.
- **step**: ADD task search @ S-WEIR (declares S-WEIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A557 `D00987.t03` (dev, turn 3)

- **utterance**: Heath Area is inside Sector 24.
- **step**: ADD relation Z-HEATH inside Z-24
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A558 `D01196.t01` (dev, turn 1)

- **utterance**: Sector 24: inspect.
- **step**: ADD task inspect @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A559 `D01196.t02` (dev, turn 2)

- **utterance**: Introduce Reservoir Field as a new zone.
- **step**: DECLARE entity Z-RESERVOIR (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A560 `D01196.t05` (dev, turn 5)

- **utterance**: Also, check Dairy Barn.
- **step**: ADD task inspect @ S-DAIRY-BARN (declares S-DAIRY-BARN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A561 `D00062.t03` (test, turn 3)

- **utterance**: Note that Relay Area lies within Sector 33.
- **step**: ADD relation Z-RELAY inside Z-33
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A562 `D00062.t04` (test, turn 4)

- **utterance**: Rule for today: keep out of Sector 33.
- **step**: ADD constraint avoid_zone @ Z-33
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A563 `D00063.t04` (test, turn 4)

- **utterance**: Under no circumstances keep out of Sector 33.
- **step**: ADD constraint avoid_zone @ Z-33
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A564 `D00063.t05` (test, turn 5)

- **utterance**: Cliff Station, keep an eye on it.
- **step**: ADD task monitor @ S-CLIFF (declares S-CLIFF)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A565 `D00272.t01` (test, turn 1)

- **utterance**: Sector 38, sweep it.
- **step**: ADD task survey @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A566 `D00273.t01` (test, turn 1)

- **utterance**: Sector 31, monitor it.
- **step**: ADD task monitor @ Z-31 (declares Z-31)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A567 `D00273.t04` (test, turn 4)

- **utterance**: Standing order - do not enter Zone V.
- **step**: ADD constraint avoid_zone @ Z-V
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A568 `D00273.t05` (test, turn 5)

- **utterance**: One more thing - patrol Bell Tower.
- **step**: ADD task patrol @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A569 `D00482.t02` (test, turn 2)

- **utterance**: Add a new zone called Crater Sector.
- **step**: DECLARE entity Z-CRATER (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A570 `D00482.t05` (test, turn 5)

- **utterance**: I want you to patrol Dam Tower.
- **step**: ADD task patrol @ S-DAM (declares S-DAM)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A571 `D00483.t02` (test, turn 2)

- **utterance**: Register a new zone named Crater Sector.
- **step**: DECLARE entity Z-CRATER (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A572 `D00692.t01` (test, turn 1)

- **utterance**: Look for Prairie Field.
- **step**: ADD task search @ Z-PRAIRIE (declares Z-PRAIRIE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A573 `D00902.t02` (test, turn 2)

- **utterance**: We have a new zone, Zone W.
- **step**: DECLARE entity Z-W (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A574 `D00903.t02` (test, turn 2)

- **utterance**: Define Glacier Sector as a new zone.
- **step**: DECLARE entity Z-GLACIER (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A575 `D00903.t05` (test, turn 5)

- **utterance**: One more thing - examine Reactor Building.
- **step**: ADD task inspect @ S-REACTOR (declares S-REACTOR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A576 `D01112.t02` (test, turn 2)

- **utterance**: We have a new zone, Sector 37.
- **step**: DECLARE entity Z-37 (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A577 `D01112.t03` (test, turn 3)

- **utterance**: Note that Zone V lies inside Sector 37.
- **step**: ADD relation Z-V inside Z-37
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A578 `D01113.t01` (test, turn 1)

- **utterance**: Delta Field, sweep it.
- **step**: ADD task survey @ Z-DELTA (declares Z-DELTA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A579 `D01113.t02` (test, turn 2)

- **utterance**: We have a new zone, Prairie Field.
- **step**: DECLARE entity Z-PRAIRIE (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A580 `D01113.t05` (test, turn 5)

- **utterance**: Customs House, circle it.
- **step**: ADD task patrol @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A581 `D00021.t01` (train, turn 1)

- **utterance**: Quarry Field: scan.
- **step**: ADD task survey @ Z-QUARRY (declares Z-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A582 `D00021.t04` (train, turn 4)

- **utterance**: Avoid Plaza Sector.
- **step**: ADD constraint avoid_zone @ Z-PLAZA
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A583 `D00021.t05` (train, turn 5)

- **utterance**: I want you to check Wind Turbine.
- **step**: ADD task inspect @ S-WIND-TURBINE (declares S-WIND-TURBINE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A584 `D00104.t03` (train, turn 3)

- **utterance**: Zone C is inside Zone D.
- **step**: ADD relation Z-C inside Z-D
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A585 `D00188.t01` (train, turn 1)

- **utterance**: Please watch Zone C.
- **step**: ADD task monitor @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A586 `D00189.t01` (train, turn 1)

- **utterance**: Quarry Field: monitor.
- **step**: ADD task monitor @ Z-QUARRY (declares Z-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A587 `D00231.t04` (train, turn 4)

- **utterance**: Do not enter Zone F.
- **step**: ADD constraint avoid_zone @ Z-F
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A588 `D00650.t01` (train, turn 1)

- **utterance**: Please monitor Basin Field.
- **step**: ADD task monitor @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A589 `D00651.t04` (train, turn 4)

- **utterance**: Important: do not enter Zone C.
- **step**: ADD constraint avoid_zone @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A590 `D00735.t01` (train, turn 1)

- **utterance**: Vineyard Area: monitor.
- **step**: ADD task monitor @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A591 `D00819.t03` (train, turn 3)

- **utterance**: Paddock Area is inside Zone D.
- **step**: ADD relation Z-PADDOCK inside Z-D
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A592 `D00819.t05` (train, turn 5)

- **utterance**: Search Grain Silo.
- **step**: ADD task search @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A593 `D00860.t01` (train, turn 1)

- **utterance**: Sector 1: patrol.
- **step**: ADD task patrol @ Z-1 (declares Z-1)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A594 `D00861.t01` (train, turn 1)

- **utterance**: I want you to watch Zone E.
- **step**: ADD task monitor @ Z-E (declares Z-E)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A595 `D01070.t04` (train, turn 4)

- **utterance**: Avoid Paddock Area.
- **step**: ADD constraint avoid_zone @ Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A596 `D01070.t05` (train, turn 5)

- **utterance**: I want you to search South Bridge.
- **step**: ADD task search @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A597 `D01071.t02` (train, turn 2)

- **utterance**: Add a new zone called Paddock Area.
- **step**: DECLARE entity Z-PADDOCK (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A598 `D01071.t04` (train, turn 4)

- **utterance**: Avoid Paddock Area.
- **step**: ADD constraint avoid_zone @ Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A599 `D01238.t03` (train, turn 3)

- **utterance**: Sector 1 is inside Zone B.
- **step**: ADD relation Z-1 inside Z-B
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A600 `D01239.t04` (train, turn 4)

- **utterance**: Do not enter Vineyard Area.
- **step**: ADD constraint avoid_zone @ Z-VINEYARD
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A601 `D00164.t04` (dev, turn 4)

- **utterance**: Sector 22 is south of Heath Area.
- **step**: ADD relation Z-22 south_of Z-HEATH
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A602 `D00165.t02` (dev, turn 2)

- **utterance**: I want you to check Gully Area.
- **step**: ADD task inspect @ Z-GULLY (declares Z-GULLY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A603 `D00165.t03` (dev, turn 3)

- **utterance**: Zone L is north of Gully Area.
- **step**: ADD relation Z-L north_of Z-GULLY
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A604 `D00165.t04` (dev, turn 4)

- **utterance**: Zone L is south of Gully Area.
- **step**: ADD relation Z-L south_of Z-GULLY
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A605 `D00374.t03` (dev, turn 3)

- **utterance**: Heath Area is north of Sector 21.
- **step**: ADD relation Z-HEATH north_of Z-21
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A606 `D00584.t01` (dev, turn 1)

- **utterance**: I want you to scan Moor Field.
- **step**: ADD task survey @ Z-MOOR (declares Z-MOOR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A607 `D00584.t02` (dev, turn 2)

- **utterance**: Sector 26: patrol.
- **step**: ADD task patrol @ Z-26 (declares Z-26)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A608 `D00584.t03` (dev, turn 3)

- **utterance**: Moor Field is north of Sector 26.
- **step**: ADD relation Z-MOOR north_of Z-26
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A609 `D00584.t05` (dev, turn 5)

- **utterance**: Cancel the Moor Field survey.
- **step**: REMOVE T-1 (ref 'the Moor Field survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A610 `D00585.t05` (dev, turn 5)

- **utterance**: Forget it, drop the Zone K survey.
- **step**: REMOVE T-1 (ref 'the Zone K survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A611 `D00794.t02` (dev, turn 2)

- **utterance**: Also, scan Sector 24.
- **step**: ADD task survey @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A612 `D00795.t01` (dev, turn 1)

- **utterance**: Watch Sector 27.
- **step**: ADD task monitor @ Z-27 (declares Z-27)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A613 `D00795.t05` (dev, turn 5)

- **utterance**: Cancel the Sector 27 monitoring.
- **step**: REMOVE T-1 (ref 'the Sector 27 monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A614 `D01004.t01` (dev, turn 1)

- **utterance**: Please survey Sector 27.
- **step**: ADD task survey @ Z-27 (declares Z-27)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A615 `D01004.t02` (dev, turn 2)

- **utterance**: Also, monitor Bluff Sector.
- **step**: ADD task monitor @ Z-BLUFF (declares Z-BLUFF)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A616 `D01004.t05` (dev, turn 5)

- **utterance**: Forget it, cancel the Sector 27 survey.
- **step**: REMOVE T-1 (ref 'the Sector 27 survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A617 `D01005.t01` (dev, turn 1)

- **utterance**: Please patrol Terrace Sector.
- **step**: ADD task patrol @ Z-TERRACE (declares Z-TERRACE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A618 `D01005.t05` (dev, turn 5)

- **utterance**: Forget it, cancel the Terrace Sector patrol.
- **step**: REMOVE T-1 (ref 'the Terrace Sector patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A619 `D01215.t01` (dev, turn 1)

- **utterance**: Also, check Zone P.
- **step**: ADD task inspect @ Z-P (declares Z-P)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A620 `D01215.t04` (dev, turn 4)

- **utterance**: Zone P is south of Zone M.
- **step**: ADD relation Z-P south_of Z-M
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A621 `D00080.t03` (test, turn 3)

- **utterance**: Sector 35: north of Glacier Sector.
- **step**: ADD relation Z-35 north_of Z-GLACIER
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A622 `D00081.t03` (test, turn 3)

- **utterance**: Note that Zone S lies north of Sector 37.
- **step**: ADD relation Z-S north_of Z-37
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A623 `D00081.t04` (test, turn 4)

- **utterance**: Zone S: south of Sector 37.
- **step**: ADD relation Z-S south_of Z-37
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A624 `D00290.t03` (test, turn 3)

- **utterance**: Prairie Field is north of Lagoon Area.
- **step**: ADD relation Z-PRAIRIE north_of Z-LAGOON
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A625 `D00291.t04` (test, turn 4)

- **utterance**: Delta Field is south of Zone S.
- **step**: ADD relation Z-DELTA south_of Z-S
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A626 `D00500.t04` (test, turn 4)

- **utterance**: Zone T is south of Zone S.
- **step**: ADD relation Z-T south_of Z-S
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A627 `D00500.t05` (test, turn 5)

- **utterance**: Abort the Zone T monitoring.
- **step**: REMOVE T-1 (ref 'the Zone T monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A628 `D00501.t01` (test, turn 1)

- **utterance**: Sector 37: patrol.
- **step**: ADD task patrol @ Z-37 (declares Z-37)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A629 `D00501.t04` (test, turn 4)

- **utterance**: Sector 37 is south of Crater Sector.
- **step**: ADD relation Z-37 south_of Z-CRATER
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A630 `D00710.t04` (test, turn 4)

- **utterance**: Dune Area is south of Lagoon Area.
- **step**: ADD relation Z-DUNE south_of Z-LAGOON
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A631 `D00711.t05` (test, turn 5)

- **utterance**: Let us drop the Zone X monitoring then.
- **step**: REMOVE T-1 (ref 'the Zone X monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A632 `D00920.t02` (test, turn 2)

- **utterance**: Examine Zone W.
- **step**: ADD task inspect @ Z-W (declares Z-W)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A633 `D00920.t04` (test, turn 4)

- **utterance**: Sector 38 is south of Zone W.
- **step**: ADD relation Z-38 south_of Z-W
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A634 `D00921.t01` (test, turn 1)

- **utterance**: Zone Y, circle it.
- **step**: ADD task patrol @ Z-Y (declares Z-Y)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A635 `D00921.t03` (test, turn 3)

- **utterance**: Note that Zone Y lies north of Zone S.
- **step**: ADD relation Z-Y north_of Z-S
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A636 `D01130.t01` (test, turn 1)

- **utterance**: Next up, Relay Area needs a search.
- **step**: ADD task search @ Z-RELAY (declares Z-RELAY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A637 `D01130.t05` (test, turn 5)

- **utterance**: We no longer need the Relay Area search; drop it.
- **step**: REMOVE T-1 (ref 'the Relay Area search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A638 `D01131.t02` (test, turn 2)

- **utterance**: Also, keep an eye on Summit Field.
- **step**: ADD task monitor @ Z-SUMMIT (declares Z-SUMMIT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A639 `D01131.t03` (test, turn 3)

- **utterance**: Sector 31 is north of Summit Field.
- **step**: ADD relation Z-31 north_of Z-SUMMIT
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A640 `D01131.t04` (test, turn 4)

- **utterance**: Sector 31 is south of Summit Field.
- **step**: ADD relation Z-31 south_of Z-SUMMIT
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A641 `D00039.t02` (train, turn 2)

- **utterance**: Watch Sector 1.
- **step**: ADD task monitor @ Z-1 (declares Z-1)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A642 `D00122.t01` (train, turn 1)

- **utterance**: Zone F: inspect.
- **step**: ADD task inspect @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A643 `D00122.t02` (train, turn 2)

- **utterance**: Marsh Area: search.
- **step**: ADD task search @ Z-MARSH (declares Z-MARSH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A644 `D00123.t05` (train, turn 5)

- **utterance**: Forget it, cancel the Sector 5 survey.
- **step**: REMOVE T-1 (ref 'the Sector 5 survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A645 `D00206.t04` (train, turn 4)

- **utterance**: Sector 5 is south of Zone J.
- **step**: ADD relation Z-5 south_of Z-J
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A646 `D00417.t01` (train, turn 1)

- **utterance**: Also, survey Plaza Sector.
- **step**: ADD task survey @ Z-PLAZA (declares Z-PLAZA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A647 `D00417.t04` (train, turn 4)

- **utterance**: Plaza Sector is south of Zone C.
- **step**: ADD relation Z-PLAZA south_of Z-C
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A648 `D00459.t01` (train, turn 1)

- **utterance**: Please patrol Meadow Area.
- **step**: ADD task patrol @ Z-MEADOW (declares Z-MEADOW)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A649 `D00668.t02` (train, turn 2)

- **utterance**: I want you to search Zone F.
- **step**: ADD task search @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A650 `D00837.t02` (train, turn 2)

- **utterance**: I want you to search Orchard Field.
- **step**: ADD task search @ Z-ORCHARD (declares Z-ORCHARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A651 `D00878.t05` (train, turn 5)

- **utterance**: Drop the Zone B patrol.
- **step**: REMOVE T-1 (ref 'the Zone B patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A652 `D00879.t04` (train, turn 4)

- **utterance**: Zone G is south of Zone I.
- **step**: ADD relation Z-G south_of Z-I
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A653 `D00962.t04` (train, turn 4)

- **utterance**: Sector 1 is south of Paddock Area.
- **step**: ADD relation Z-1 south_of Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A654 `D00962.t05` (train, turn 5)

- **utterance**: Drop the Sector 1 monitoring.
- **step**: REMOVE T-1 (ref 'the Sector 1 monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A655 `D01047.t01` (train, turn 1)

- **utterance**: Please survey Marsh Area.
- **step**: ADD task survey @ Z-MARSH (declares Z-MARSH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A656 `D01047.t02` (train, turn 2)

- **utterance**: Please survey Vineyard Area.
- **step**: ADD task survey @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A657 `D01172.t01` (train, turn 1)

- **utterance**: Sector 6: scan.
- **step**: ADD task survey @ Z-6 (declares Z-6)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A658 `D01172.t02` (train, turn 2)

- **utterance**: I want you to inspect Sector 2.
- **step**: ADD task inspect @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A659 `D01256.t01` (train, turn 1)

- **utterance**: Please patrol Vineyard Area.
- **step**: ADD task patrol @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A660 `D01257.t04` (train, turn 4)

- **utterance**: Sector 3 is south of Zone J.
- **step**: ADD relation Z-3 south_of Z-J
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A661 `D00166.t02` (dev, turn 2)

- **utterance**: Watch Sector 25.
- **step**: ADD task monitor @ Z-25 (declares Z-25)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A662 `D00166.t05` (dev, turn 5)

- **utterance**: I want you to monitor Zone R as a backup.
- **step**: ADD task monitor @ Z-R role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A663 `D00167.t01` (dev, turn 1)

- **utterance**: Patrol Sector 25.
- **step**: ADD task patrol @ Z-25 (declares Z-25)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A664 `D00167.t04` (dev, turn 4)

- **utterance**: On second thought, move the Zone M patrol to Sector 25.
- **step**: MODIFY T-2 target -> Z-25 (ref 'the Zone M patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A665 `D00167.t05` (dev, turn 5)

- **utterance**: Also, patrol Sector 25 as a backup.
- **step**: ADD task patrol @ Z-25 role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A666 `D00376.t02` (dev, turn 2)

- **utterance**: Also, inspect Zone R.
- **step**: ADD task inspect @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A667 `D00376.t03` (dev, turn 3)

- **utterance**: Please check Terrace Sector.
- **step**: ADD task inspect @ Z-TERRACE
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A668 `D00377.t01` (dev, turn 1)

- **utterance**: Please patrol Zone Q.
- **step**: ADD task patrol @ Z-Q (declares Z-Q)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A669 `D00586.t03` (dev, turn 3)

- **utterance**: Please monitor Heath Area.
- **step**: ADD task monitor @ Z-HEATH
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A670 `D00586.t04` (dev, turn 4)

- **utterance**: Move the Sector 28 monitoring to Heath Area.
- **step**: MODIFY T-2 target -> Z-HEATH (ref 'the Sector 28 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A671 `D00586.t05` (dev, turn 5)

- **utterance**: I want you to watch Heath Area as backup.
- **step**: ADD task monitor @ Z-HEATH role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A672 `D00796.t04` (dev, turn 4)

- **utterance**: On second thought, move the Sector 23 monitoring to Lakeshore Field.
- **step**: MODIFY T-2 target -> Z-LAKESHORE (ref 'the Sector 23 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A673 `D00797.t05` (dev, turn 5)

- **utterance**: Please watch Sector 25 as a backup.
- **step**: ADD task monitor @ Z-25 role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A674 `D01006.t02` (dev, turn 2)

- **utterance**: Sector 27: check.
- **step**: ADD task inspect @ Z-27 (declares Z-27)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A675 `D01006.t03` (dev, turn 3)

- **utterance**: Check Zone Q.
- **step**: ADD task inspect @ Z-Q
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A676 `D01006.t06` (dev, turn 6)

- **utterance**: Forget it, drop the Sector 27 inspection.
- **step**: REMOVE T-2 (ref 'the Sector 27 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A677 `D01007.t01` (dev, turn 1)

- **utterance**: Sector 23: inspect.
- **step**: ADD task inspect @ Z-23 (declares Z-23)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A678 `D01216.t03` (dev, turn 3)

- **utterance**: Please monitor Hillside Area.
- **step**: ADD task monitor @ Z-HILLSIDE
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A679 `D01216.t05` (dev, turn 5)

- **utterance**: Also, monitor Hillside Area as a backup.
- **step**: ADD task monitor @ Z-HILLSIDE role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A680 `D01217.t01` (dev, turn 1)

- **utterance**: Also, inspect Zone N.
- **step**: ADD task inspect @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A681 `D00082.t01` (test, turn 1)

- **utterance**: Crater Sector: monitor.
- **step**: ADD task monitor @ Z-CRATER (declares Z-CRATER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A682 `D00082.t02` (test, turn 2)

- **utterance**: Delta Field: watch.
- **step**: ADD task monitor @ Z-DELTA (declares Z-DELTA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A683 `D00082.t04` (test, turn 4)

- **utterance**: Move the Delta Field monitoring to Crater Sector.
- **step**: MODIFY T-2 target -> Z-CRATER (ref 'the Delta Field monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A684 `D00083.t04` (test, turn 4)

- **utterance**: Change of plan: relocate the Zone Z inspection over to Summit Field.
- **step**: MODIFY T-2 target -> Z-SUMMIT (ref 'the Zone Z inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A685 `D00083.t05` (test, turn 5)

- **utterance**: One more thing - take a look at Summit Field as the fallback.
- **step**: ADD task inspect @ Z-SUMMIT role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A686 `D00083.t06` (test, turn 6)

- **utterance**: Let us scrap the Zone Z inspection then.
- **step**: REMOVE T-2 (ref 'the Zone Z inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A687 `D00292.t03` (test, turn 3)

- **utterance**: Keep an eye on Zone X.
- **step**: ADD task monitor @ Z-X
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A688 `D00292.t04` (test, turn 4)

- **utterance**: Redirect the Dune Area monitoring to Zone X.
- **step**: MODIFY T-2 target -> Z-X (ref 'the Dune Area monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A689 `D00293.t05` (test, turn 5)

- **utterance**: Watch Delta Field as backup.
- **step**: ADD task monitor @ Z-DELTA role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A690 `D00293.t06` (test, turn 6)

- **utterance**: Drop the Glacier Sector monitoring.
- **step**: REMOVE T-2 (ref 'the Glacier Sector monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A691 `D00503.t03` (test, turn 3)

- **utterance**: Go ahead and circle Sector 33.
- **step**: ADD task patrol @ Z-33
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A692 `D00712.t06` (test, turn 6)

- **utterance**: Let us abort the Dune Area monitoring then.
- **step**: REMOVE T-2 (ref 'the Dune Area monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A693 `D00713.t03` (test, turn 3)

- **utterance**: Circle Zone W.
- **step**: ADD task patrol @ Z-W
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A694 `D00713.t04` (test, turn 4)

- **utterance**: Redirect the Zone S patrol to Zone W.
- **step**: MODIFY T-2 target -> Z-W (ref 'the Zone S patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A695 `D00922.t05` (test, turn 5)

- **utterance**: One more thing - keep an eye on Summit Field as reserve.
- **step**: ADD task monitor @ Z-SUMMIT role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A696 `D00922.t06` (test, turn 6)

- **utterance**: Let us scrap the Crater Sector monitoring then.
- **step**: REMOVE T-2 (ref 'the Crater Sector monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A697 `D00923.t06` (test, turn 6)

- **utterance**: Please cancel the Zone Y monitoring entirely.
- **step**: REMOVE T-2 (ref 'the Zone Y monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A698 `D01132.t03` (test, turn 3)

- **utterance**: Go ahead and keep an eye on Delta Field.
- **step**: ADD task monitor @ Z-DELTA
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A699 `D01132.t04` (test, turn 4)

- **utterance**: Change of plan: relocate the Zone Z monitoring over to Delta Field.
- **step**: MODIFY T-2 target -> Z-DELTA (ref 'the Zone Z monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A700 `D01133.t06` (test, turn 6)

- **utterance**: Drop the Sector 35 survey.
- **step**: REMOVE T-2 (ref 'the Sector 35 survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A701 `D00040.t01` (train, turn 1)

- **utterance**: I want you to check Zone B (also known as sector bravo).
- **step**: ADD task inspect @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A702 `D00040.t02` (train, turn 2)

- **utterance**: I want you to inspect Sector 5.
- **step**: ADD task inspect @ Z-5 (declares Z-5)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A703 `D00041.t01` (train, turn 1)

- **utterance**: Please survey Zone C.
- **step**: ADD task survey @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A704 `D00125.t01` (train, turn 1)

- **utterance**: Zone J: check.
- **step**: ADD task inspect @ Z-J (declares Z-J)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A705 `D00209.t02` (train, turn 2)

- **utterance**: Also, watch Zone A (also known as sector alpha).
- **step**: ADD task monitor @ Z-A (declares Z-A)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A706 `D00250.t01` (train, turn 1)

- **utterance**: Also, monitor Zone I.
- **step**: ADD task monitor @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A707 `D00251.t06` (train, turn 6)

- **utterance**: Drop the Sector 4 monitoring.
- **step**: REMOVE T-2 (ref 'the Sector 4 monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A708 `D00334.t05` (train, turn 5)

- **utterance**: I want you to monitor Sector 2 as backup.
- **step**: ADD task monitor @ Z-2 role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A709 `D00334.t06` (train, turn 6)

- **utterance**: Cancel the Zone F monitoring.
- **step**: REMOVE T-2 (ref 'the Zone F monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A710 `D00335.t06` (train, turn 6)

- **utterance**: Forget it, cancel the Zone I inspection.
- **step**: REMOVE T-2 (ref 'the Zone I inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A711 `D00460.t04` (train, turn 4)

- **utterance**: On second thought, move the Zone E survey to Zone G.
- **step**: MODIFY T-2 target -> Z-G (ref 'the Zone E survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A712 `D00545.t05` (train, turn 5)

- **utterance**: Also, monitor Orchard Field as backup.
- **step**: ADD task monitor @ Z-ORCHARD role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A713 `D00671.t03` (train, turn 3)

- **utterance**: Watch Vineyard Area.
- **step**: ADD task monitor @ Z-VINEYARD
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A714 `D00881.t03` (train, turn 3)

- **utterance**: Please check Marsh Area.
- **step**: ADD task inspect @ Z-MARSH
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A715 `D00881.t05` (train, turn 5)

- **utterance**: Also, inspect Marsh Area as a backup.
- **step**: ADD task inspect @ Z-MARSH role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A716 `D01048.t01` (train, turn 1)

- **utterance**: Check Zone F.
- **step**: ADD task inspect @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A717 `D01048.t05` (train, turn 5)

- **utterance**: Check Zone F as a backup.
- **step**: ADD task inspect @ Z-F role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A718 `D01049.t03` (train, turn 3)

- **utterance**: Check Zone H.
- **step**: ADD task inspect @ Z-H
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A719 `D01091.t02` (train, turn 2)

- **utterance**: Please inspect Zone A (also known as sector alpha).
- **step**: ADD task inspect @ Z-A (declares Z-A)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A720 `D01091.t06` (train, turn 6)

- **utterance**: Cancel the Zone A inspection.
- **step**: REMOVE T-2 (ref 'the Zone A inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A721 `D00137.t04` (dev, turn 4)

- **utterance**: Keep it for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A722 `D00138.t02` (dev, turn 2)

- **utterance**: Search Weir Station.
- **step**: ADD task search @ S-WEIR (declares S-WEIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A723 `D00139.t04` (dev, turn 4)

- **utterance**: Do this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A724 `D00347.t03` (dev, turn 3)

- **utterance**: Do the Zone R monitoring from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A725 `D00348.t01` (dev, turn 1)

- **utterance**: Please search Sector 25 for 10 minutes.
- **step**: ADD task search @ Z-25 (declares Z-25) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A726 `D00348.t03` (dev, turn 3)

- **utterance**: Keep the Sector 25 search by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A727 `D00349.t01` (dev, turn 1)

- **utterance**: Search Sector 28 for 10 minutes.
- **step**: ADD task search @ Z-28 (declares Z-28) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A728 `D00557.t03` (dev, turn 3)

- **utterance**: Do the Zone P inspection from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A729 `D00558.t03` (dev, turn 3)

- **utterance**: Keep the Zone K monitoring for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A730 `D00559.t02` (dev, turn 2)

- **utterance**: Ferry Terminal: patrol.
- **step**: ADD task patrol @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A731 `D00559.t04` (dev, turn 4)

- **utterance**: Do that for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A732 `D00767.t02` (dev, turn 2)

- **utterance**: Please scan Beacon Mast.
- **step**: ADD task survey @ S-BEACON (declares S-BEACON)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A733 `D00768.t01` (dev, turn 1)

- **utterance**: Also, check Zone M for 10 minutes.
- **step**: ADD task inspect @ Z-M (declares Z-M) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A734 `D00768.t03` (dev, turn 3)

- **utterance**: Keep the Zone M inspection by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A735 `D00769.t01` (dev, turn 1)

- **utterance**: Please scan Sector 24 at 10:00 for 20 minutes.
- **step**: ADD task survey @ Z-24 (declares Z-24) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A736 `D00769.t03` (dev, turn 3)

- **utterance**: Do the Sector 24 survey from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A737 `D00979.t01` (dev, turn 1)

- **utterance**: I want you to search Sector 21 from 09:00 to 09:30.
- **step**: ADD task search @ Z-21 (declares Z-21) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A738 `D01187.t01` (dev, turn 1)

- **utterance**: Please check Gully Area at 10:00 for 20 minutes.
- **step**: ADD task inspect @ Z-GULLY (declares Z-GULLY) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A739 `D01187.t02` (dev, turn 2)

- **utterance**: Chapel Tower: search.
- **step**: ADD task search @ S-CHAPEL (declares S-CHAPEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A740 `D01189.t03` (dev, turn 3)

- **utterance**: Keep the Sector 26 survey for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A741 `D00053.t03` (test, turn 3)

- **utterance**: The Sector 32 inspection runs from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A742 `D00055.t01` (test, turn 1)

- **utterance**: I want you to examine Relay Area at 10:00 for 20 minutes.
- **step**: ADD task inspect @ Z-RELAY (declares Z-RELAY) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical'] hard_sets=['hard_temporal', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A743 `D00055.t04` (test, turn 4)

- **utterance**: Do that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A744 `D00263.t02` (test, turn 2)

- **utterance**: One more thing - search Tide Gate.
- **step**: ADD task search @ S-TIDE-GATE (declares S-TIDE-GATE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A745 `D00263.t04` (test, turn 4)

- **utterance**: Schedule it for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A746 `D00264.t01` (test, turn 1)

- **utterance**: Go ahead and monitor Zone U at 10:00 for 20 minutes.
- **step**: ADD task monitor @ Z-U (declares Z-U) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A747 `D00264.t03` (test, turn 3)

- **utterance**: Schedule the Zone U monitoring by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A748 `D00265.t01` (test, turn 1)

- **utterance**: One more thing - circle Sector 34 from 09:00 to 09:30.
- **step**: ADD task patrol @ Z-34 (declares Z-34) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A749 `D00265.t04` (test, turn 4)

- **utterance**: Schedule that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A750 `D00473.t03` (test, turn 3)

- **utterance**: Do the Sector 31 survey for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A751 `D00474.t01` (test, turn 1)

- **utterance**: Zone T, inspect it from 09:00 to 09:30.
- **step**: ADD task inspect @ Z-T (declares Z-T) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A752 `D00475.t01` (test, turn 1)

- **utterance**: Monitor Sector 38 for 10 minutes.
- **step**: ADD task monitor @ Z-38 (declares Z-38) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A753 `D00683.t04` (test, turn 4)

- **utterance**: That runs for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A754 `D00684.t01` (test, turn 1)

- **utterance**: Go ahead and map Zone S (also known as sector sierra) from 09:00 to 09:30.
- **step**: ADD task survey @ Z-S (declares Z-S) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A755 `D00684.t03` (test, turn 3)

- **utterance**: Limit the Zone S survey to from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A756 `D00893.t01` (test, turn 1)

- **utterance**: Next up, Zone T needs a survey from 09:00 to 09:30.
- **step**: ADD task survey @ Z-T (declares Z-T) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A757 `D01103.t02` (test, turn 2)

- **utterance**: Airship Hangar, inspect it.
- **step**: ADD task inspect @ S-AIRSHIP (declares S-AIRSHIP)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A758 `D01104.t03` (test, turn 3)

- **utterance**: Keep the Sector 38 patrol from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A759 `D01104.t04` (test, turn 4)

- **utterance**: Do this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A760 `D01105.t01` (test, turn 1)

- **utterance**: I want you to watch Zone U from 09:00 to 09:30.
- **step**: ADD task monitor @ Z-U (declares Z-U) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A761 `D00012.t02` (train, turn 2)

- **utterance**: Rail Yard: monitor.
- **step**: ADD task monitor @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A762 `D00096.t03` (train, turn 3)

- **utterance**: Keep the Zone J inspection from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A763 `D00096.t04` (train, turn 4)

- **utterance**: Do this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A764 `D00097.t02` (train, turn 2)

- **utterance**: Water Plant: scan.
- **step**: ADD task survey @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A765 `D00181.t02` (train, turn 2)

- **utterance**: I want you to watch Old Mill.
- **step**: ADD task monitor @ S-OLD-MILL (declares S-OLD-MILL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A766 `D00221.t01` (train, turn 1)

- **utterance**: Please check Paddock Area at 10:00 for 20 minutes.
- **step**: ADD task inspect @ Z-PADDOCK (declares Z-PADDOCK) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A767 `D00389.t04` (train, turn 4)

- **utterance**: Keep this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A768 `D00432.t01` (train, turn 1)

- **utterance**: Inspect Zone E at 10:00 for 20 minutes.
- **step**: ADD task inspect @ Z-E (declares Z-E) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A769 `D00516.t03` (train, turn 3)

- **utterance**: Do the Zone C monitoring from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A770 `D00600.t01` (train, turn 1)

- **utterance**: Patrol Meadow Area for 10 minutes.
- **step**: ADD task patrol @ Z-MEADOW (declares Z-MEADOW) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A771 `D00601.t03` (train, turn 3)

- **utterance**: Keep the Sector 3 monitoring for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A772 `D00601.t04` (train, turn 4)

- **utterance**: Keep this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A773 `D00641.t01` (train, turn 1)

- **utterance**: Also, patrol Zone J at 10:00 for 20 minutes.
- **step**: ADD task patrol @ Z-J (declares Z-J) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A774 `D00642.t02` (train, turn 2)

- **utterance**: Rail Yard: monitor.
- **step**: ADD task monitor @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A775 `D00811.t01` (train, turn 1)

- **utterance**: Monitor Plaza Sector from 09:00 to 09:30.
- **step**: ADD task monitor @ Z-PLAZA (declares Z-PLAZA) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A776 `D00852.t04` (train, turn 4)

- **utterance**: Keep it for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A777 `D00853.t02` (train, turn 2)

- **utterance**: Survey Timber Warehouse.
- **step**: ADD task survey @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A778 `D00936.t04` (train, turn 4)

- **utterance**: Do this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A779 `D01021.t04` (train, turn 4)

- **utterance**: Keep that for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A780 `D01063.t02` (train, turn 2)

- **utterance**: Please patrol Grain Silo.
- **step**: ADD task patrol @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A781 `D00159.t02` (dev, turn 2)

- **utterance**: Search Ridge Station from 09:00 to 09:30.
- **step**: ADD task search @ S-RIDGE (declares S-RIDGE) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A782 `D00160.t02` (dev, turn 2)

- **utterance**: I want you to monitor Dairy Barn from 09:00 to 09:30.
- **step**: ADD task monitor @ S-DAIRY-BARN (declares S-DAIRY-BARN) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A783 `D00160.t06` (dev, turn 6)

- **utterance**: Do this one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A784 `D00161.t02` (dev, turn 2)

- **utterance**: Monitor Tram Depot from 09:00 to 09:30.
- **step**: ADD task monitor @ S-TRAM (declares S-TRAM) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A785 `D00369.t06` (dev, turn 6)

- **utterance**: Do this one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A786 `D00370.t03` (dev, turn 3)

- **utterance**: Start the Quarry Depot monitoring after the Zone O inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A787 `D00371.t06` (dev, turn 6)

- **utterance**: Keep it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A788 `D00579.t02` (dev, turn 2)

- **utterance**: Check Coastal Hangar from 09:00 to 09:30.
- **step**: ADD task inspect @ S-COASTAL (declares S-COASTAL) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A789 `D00579.t06` (dev, turn 6)

- **utterance**: Do that one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A790 `D00580.t06` (dev, turn 6)

- **utterance**: Do it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A791 `D00581.t01` (dev, turn 1)

- **utterance**: Search Moor Field from 12:00 to 13:00.
- **step**: ADD task search @ Z-MOOR (declares Z-MOOR) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A792 `D00581.t05` (dev, turn 5)

- **utterance**: Check Terrace Sector.
- **step**: ADD task inspect @ Z-TERRACE (declares Z-TERRACE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A793 `D00581.t06` (dev, turn 6)

- **utterance**: Do this one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A794 `D00789.t03` (dev, turn 3)

- **utterance**: Start the Weir Station search after the Gully Area inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A795 `D00790.t01` (dev, turn 1)

- **utterance**: I want you to survey Zone R from 12:00 to 13:00.
- **step**: ADD task survey @ Z-R (declares Z-R) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A796 `D00791.t02` (dev, turn 2)

- **utterance**: Inspect Tram Depot from 09:00 to 09:30.
- **step**: ADD task inspect @ S-TRAM (declares S-TRAM) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A797 `D01000.t03` (dev, turn 3)

- **utterance**: Do the Canal Lock survey only after the Sector 25 survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A798 `D01000.t04` (dev, turn 4)

- **utterance**: No flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A799 `D01209.t04` (dev, turn 4)

- **utterance**: No flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A800 `D01210.t06` (dev, turn 6)

- **utterance**: Do that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A801 `D00077.t03` (test, turn 3)

- **utterance**: Do the Old Quarry patrol only after the Lagoon Area monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=['hard_temporal', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A802 `D00285.t01` (test, turn 1)

- **utterance**: Next up, Dune Area needs a patrol from 12:00 to 13:00.
- **step**: ADD task patrol @ Z-DUNE (declares Z-DUNE) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A803 `D00285.t02` (test, turn 2)

- **utterance**: Go ahead and look for Customs House from 09:00 to 09:30.
- **step**: ADD task search @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A804 `D00285.t05` (test, turn 5)

- **utterance**: One more thing - keep an eye on Zone Y.
- **step**: ADD task monitor @ Z-Y (declares Z-Y)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A805 `D00285.t06` (test, turn 6)

- **utterance**: Limit that one to at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A806 `D00287.t02` (test, turn 2)

- **utterance**: One more thing - search Sea Bridge from 09:00 to 09:30.
- **step**: ADD task search @ S-SEA (declares S-SEA) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A807 `D00496.t02` (test, turn 2)

- **utterance**: Go ahead and observe Dam Tower from 09:00 to 09:30.
- **step**: ADD task monitor @ S-DAM (declares S-DAM) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A808 `D00496.t04` (test, turn 4)

- **utterance**: Be advised: ground the swarm at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A809 `D00497.t04` (test, turn 4)

- **utterance**: Be advised: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A810 `D00497.t06` (test, turn 6)

- **utterance**: Schedule it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A811 `D00705.t02` (test, turn 2)

- **utterance**: Also, examine Reactor Building from 09:00 to 09:30.
- **step**: ADD task inspect @ S-REACTOR (declares S-REACTOR) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical'] hard_sets=['hard_temporal', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A812 `D00705.t04` (test, turn 4)

- **utterance**: Heads up: ground the swarm at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A813 `D00705.t05` (test, turn 5)

- **utterance**: Please observe Zone U.
- **step**: ADD task monitor @ Z-U (declares Z-U)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A814 `D00707.t01` (test, turn 1)

- **utterance**: Look for Sector 34 from 12:00 to 13:00.
- **step**: ADD task search @ Z-34 (declares Z-34) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical'] hard_sets=['hard_temporal', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A815 `D00707.t06` (test, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=['hard_temporal', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A816 `D00915.t06` (test, turn 6)

- **utterance**: That one runs at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A817 `D00917.t05` (test, turn 5)

- **utterance**: Lagoon Area, search it.
- **step**: ADD task search @ Z-LAGOON (declares Z-LAGOON)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A818 `D00917.t06` (test, turn 6)

- **utterance**: This one runs at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A819 `D01126.t03` (test, turn 3)

- **utterance**: The Observatory Dome monitoring comes after the Lagoon Area search.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A820 `D01126.t06` (test, turn 6)

- **utterance**: Limit it to at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A821 `D00033.t01` (train, turn 1)

- **utterance**: Inspect Sector 6 from 12:00 to 13:00.
- **step**: ADD task inspect @ Z-6 (declares Z-6) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A822 `D00033.t04` (train, turn 4)

- **utterance**: Heads up: no flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A823 `D00202.t03` (train, turn 3)

- **utterance**: Do the Brick Hangar inspection only after the Sector 4 patrol.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A824 `D00243.t05` (train, turn 5)

- **utterance**: Also, watch Zone G.
- **step**: ADD task monitor @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A825 `D00328.t02` (train, turn 2)

- **utterance**: Watch Wind Turbine from 09:00 to 09:30.
- **step**: ADD task monitor @ S-WIND-TURBINE (declares S-WIND-TURBINE) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A826 `D00413.t03` (train, turn 3)

- **utterance**: Do the Brick Hangar monitoring only after the Zone H survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A827 `D00453.t04` (train, turn 4)

- **utterance**: No flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A828 `D00622.t01` (train, turn 1)

- **utterance**: Scan Sector 3 from 12:00 to 13:00.
- **step**: ADD task survey @ Z-3 (declares Z-3) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A829 `D00622.t03` (train, turn 3)

- **utterance**: Start the West Station inspection after the Sector 3 survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A830 `D00622.t05` (train, turn 5)

- **utterance**: Also, watch Paddock Area.
- **step**: ADD task monitor @ Z-PADDOCK (declares Z-PADDOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A831 `D00873.t02` (train, turn 2)

- **utterance**: I want you to check Rail Yard from 09:00 to 09:30.
- **step**: ADD task inspect @ S-RAIL-YARD (declares S-RAIL-YARD) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A832 `D00875.t02` (train, turn 2)

- **utterance**: Also, scan West Station from 09:00 to 09:30.
- **step**: ADD task survey @ S-WEST (declares S-WEST) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A833 `D00957.t03` (train, turn 3)

- **utterance**: Start the Pump House survey after the Plaza Sector search.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A834 `D00958.t02` (train, turn 2)

- **utterance**: Please survey South Bridge from 09:00 to 09:30.
- **step**: ADD task survey @ S-SOUTH (declares S-SOUTH) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A835 `D00959.t02` (train, turn 2)

- **utterance**: Please patrol Rail Yard from 09:00 to 09:30.
- **step**: ADD task patrol @ S-RAIL-YARD (declares S-RAIL-YARD) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A836 `D01084.t04` (train, turn 4)

- **utterance**: Heads up: no flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A837 `D01251.t06` (train, turn 6)

- **utterance**: Do that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A838 `D01252.t05` (train, turn 5)

- **utterance**: I want you to monitor Basin Field.
- **step**: ADD task monitor @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A839 `D01253.t05` (train, turn 5)

- **utterance**: Check Orchard Field.
- **step**: ADD task inspect @ Z-ORCHARD (declares Z-ORCHARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A840 `D01253.t06` (train, turn 6)

- **utterance**: Keep that one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A841 `D00157.t01` (dev, turn 1)

- **utterance**: Keep on the tanker: track it along Route Silver.
- **step**: ADD task track @ R-SILVER (declares R-SILVER) params={'subject': 'the tanker'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A842 `D00157.t03` (dev, turn 3)

- **utterance**: Make it the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A843 `D00157.t06` (dev, turn 6)

- **utterance**: Forget it, drop the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A844 `D00158.t01` (dev, turn 1)

- **utterance**: Track the minibus along Willow Lane.
- **step**: ADD task track @ R-WILLOW (declares R-WILLOW) params={'subject': 'the minibus'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A845 `D00158.t06` (dev, turn 6)

- **utterance**: Drop the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A846 `D00367.t04` (dev, turn 4)

- **utterance**: When that is done, return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A847 `D00367.t05` (dev, turn 5)

- **utterance**: Make the Route Crimson tracking the secondary target now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Crimson tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A848 `D00577.t02` (dev, turn 2)

- **utterance**: Get the medical kit over to Waypoint Papa: deliver it there.
- **step**: ADD task deliver @ W-PAPA (declares W-PAPA) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A849 `D00577.t05` (dev, turn 5)

- **utterance**: Make the Route Violet tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Violet tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A850 `D00577.t06` (dev, turn 6)

- **utterance**: Cancel the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A851 `D00578.t04` (dev, turn 4)

- **utterance**: Return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A852 `D00578.t05` (dev, turn 5)

- **utterance**: Make the Route Amber tracking the secondary target now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Amber tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A853 `D00578.t06` (dev, turn 6)

- **utterance**: Drop the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A854 `D00787.t02` (dev, turn 2)

- **utterance**: Drop off the medical kit to Waypoint Lima.
- **step**: ADD task deliver @ W-LIMA (declares W-LIMA) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A855 `D00788.t04` (dev, turn 4)

- **utterance**: Return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A856 `D00788.t06` (dev, turn 6)

- **utterance**: Drop the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A857 `D00997.t04` (dev, turn 4)

- **utterance**: When that is done, return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A858 `D00998.t03` (dev, turn 3)

- **utterance**: Make this one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A859 `D01207.t01` (dev, turn 1)

- **utterance**: Keep on the minibus: follow it along Route Indigo.
- **step**: ADD task track @ R-INDIGO (declares R-INDIGO) params={'subject': 'the minibus'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A860 `D01207.t04` (dev, turn 4)

- **utterance**: Return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A861 `D00073.t05` (test, turn 5)

- **utterance**: Set the Maple Lane tracking the next priority now.
- **step**: MODIFY T-1 rank=2 (ref 'the Maple Lane tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A862 `D00074.t02` (test, turn 2)

- **utterance**: Drop off the medical kit to Waypoint Zulu.
- **step**: ADD task deliver @ W-ZULU (declares W-ZULU) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A863 `D00074.t04` (test, turn 4)

- **utterance**: Return to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A864 `D00074.t05` (test, turn 5)

- **utterance**: Make the Route Cobalt tracking second priority now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Cobalt tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A865 `D00283.t04` (test, turn 4)

- **utterance**: Afterwards, come back to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A866 `D00284.t01` (test, turn 1)

- **utterance**: Keep on the motorcade: follow it along Route Ebony.
- **step**: ADD task track @ R-EBONY (declares R-EBONY) params={'subject': 'the motorcade'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A867 `D00284.t04` (test, turn 4)

- **utterance**: When that is done, return to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A868 `D00493.t02` (test, turn 2)

- **utterance**: Take the medical kit to Waypoint Tango and deliver it.
- **step**: ADD task deliver @ W-TANGO (declares W-TANGO) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A869 `D00493.t03` (test, turn 3)

- **utterance**: Actually, make that the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A870 `D00494.t03` (test, turn 3)

- **utterance**: Set that number one now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A871 `D00494.t04` (test, turn 4)

- **utterance**: Home Pad, come back to it by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A872 `D00494.t05` (test, turn 5)

- **utterance**: Actually, mark the Jade Corridor tracking the next priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Jade Corridor tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A873 `D00703.t01` (test, turn 1)

- **utterance**: Follow the quad bike on Jade Corridor.
- **step**: ADD task track @ R-JADE (declares R-JADE) params={'subject': 'the quad bike'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A874 `D00703.t04` (test, turn 4)

- **utterance**: Afterwards, return to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A875 `D00704.t04` (test, turn 4)

- **utterance**: Return to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=['hard_temporal']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A876 `D00913.t01` (test, turn 1)

- **utterance**: Follow the motorcade along Route Cobalt.
- **step**: ADD task track @ R-COBALT (declares R-COBALT) params={'subject': 'the motorcade'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A877 `D00914.t02` (test, turn 2)

- **utterance**: Drop off the medical kit to Waypoint Uniform.
- **step**: ADD task deliver @ W-UNIFORM (declares W-UNIFORM) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A878 `D01123.t05` (test, turn 5)

- **utterance**: Make the Maple Lane tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Maple Lane tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A879 `D01124.t01` (test, turn 1)

- **utterance**: Stay on the bus down Route Cobalt: tail it.
- **step**: ADD task track @ R-COBALT (declares R-COBALT) params={'subject': 'the bus'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A880 `D01124.t02` (test, turn 2)

- **utterance**: Take the medical kit to Waypoint Yankee and bring it.
- **step**: ADD task deliver @ W-YANKEE (declares W-YANKEE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A881 `D00199.t03` (train, turn 3)

- **utterance**: Make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A882 `D00200.t05` (train, turn 5)

- **utterance**: Make the Birch Path tracking second priority now.
- **step**: MODIFY T-1 rank=2 (ref 'the Birch Path tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A883 `D00325.t06` (train, turn 6)

- **utterance**: Forget it, drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A884 `D00410.t06` (train, turn 6)

- **utterance**: Drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A885 `D00451.t01` (train, turn 1)

- **utterance**: Keep on the red pickup: follow it along Route Red (also known as the red corridor).
- **step**: ADD task track @ R-RED (declares R-RED) params={'subject': 'the red pickup'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A886 `D00451.t03` (train, turn 3)

- **utterance**: Actually, make that the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A887 `D00536.t06` (train, turn 6)

- **utterance**: Forget it, drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A888 `D00620.t02` (train, turn 2)

- **utterance**: Drop off the medical kit to Waypoint Four.
- **step**: ADD task deliver @ W-FOUR (declares W-FOUR) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A889 `D00620.t04` (train, turn 4)

- **utterance**: When that is done, return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A890 `D00661.t06` (train, turn 6)

- **utterance**: Forget it, cancel the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A891 `D00829.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint Four: drop off it there.
- **step**: ADD task deliver @ W-FOUR (declares W-FOUR) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A892 `D00829.t05` (train, turn 5)

- **utterance**: Actually, make the Route Gold tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Gold tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A893 `D00830.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint Five: drop off it there.
- **step**: ADD task deliver @ W-FIVE (declares W-FIVE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A894 `D00871.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint Eight: deliver it there.
- **step**: ADD task deliver @ W-EIGHT (declares W-EIGHT) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A895 `D00871.t03` (train, turn 3)

- **utterance**: Make that the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A896 `D00955.t05` (train, turn 5)

- **utterance**: Actually, make the Route Brown tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Brown tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A897 `D00956.t01` (train, turn 1)

- **utterance**: Follow the convoy along Route Brown.
- **step**: ADD task track @ R-BROWN (declares R-BROWN) params={'subject': 'the convoy'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A898 `D01082.t04` (train, turn 4)

- **utterance**: Return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A899 `D01166.t02` (train, turn 2)

- **utterance**: Deliver the medical kit to Waypoint Seven.
- **step**: ADD task deliver @ W-SEVEN (declares W-SEVEN) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A900 `D01166.t04` (train, turn 4)

- **utterance**: When that is done, return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A901 `D00358.t01` (dev, turn 1)

- **utterance**: Inspect Zone L (also known as sector lima).
- **step**: ADD task inspect @ Z-L (declares Z-L)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A902 `D00358.t02` (dev, turn 2)

- **utterance**: Land on Zone L.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A903 `D00358.t06` (dev, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A904 `D00359.t05` (dev, turn 5)

- **utterance**: Deploy the ground robots to Quarry Depot.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A905 `D00362.t02` (dev, turn 2)

- **utterance**: Refuel at Zone O.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A906 `D00570.t05` (dev, turn 5)

- **utterance**: Refuel at Weir Station.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A907 `D00778.t01` (dev, turn 1)

- **utterance**: Please patrol Sector 27.
- **step**: ADD task patrol @ Z-27 (declares Z-27)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A908 `D00779.t02` (dev, turn 2)

- **utterance**: Land on Sector 26.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A909 `D00780.t01` (dev, turn 1)

- **utterance**: Please survey Reservoir Field.
- **step**: ADD task survey @ Z-RESERVOIR (declares Z-RESERVOIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A910 `D00780.t05` (dev, turn 5)

- **utterance**: Land on Tram Depot.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A911 `D00782.t06` (dev, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A912 `D00988.t02` (dev, turn 2)

- **utterance**: Deploy the ground robots to Hillside Area.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A913 `D00988.t03` (dev, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A914 `D00988.t06` (dev, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A915 `D00991.t06` (dev, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A916 `D01198.t02` (dev, turn 2)

- **utterance**: Refuel at Sector 28.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A917 `D01199.t05` (dev, turn 5)

- **utterance**: Refuel at Radar Dome.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A918 `D01199.t06` (dev, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A919 `D01201.t04` (dev, turn 4)

- **utterance**: Chapel Tower: watch.
- **step**: ADD task monitor @ S-CHAPEL (declares S-CHAPEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A920 `D01202.t05` (dev, turn 5)

- **utterance**: Deploy the ground robots to Canal Lock.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A921 `D00064.t03` (test, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A922 `D00065.t01` (test, turn 1)

- **utterance**: One more thing - monitor Prairie Field.
- **step**: ADD task monitor @ Z-PRAIRIE (declares Z-PRAIRIE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A923 `D00066.t02` (test, turn 2)

- **utterance**: Can you paint Zone T?
- **step**: UNSUPPORTED action 'paint'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unsupported', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A924 `D00066.t04` (test, turn 4)

- **utterance**: One more thing - examine Observatory Dome.
- **step**: ADD task inspect @ S-OBSERVATORY-DOME (declares S-OBSERVATORY-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A925 `D00066.t06` (test, turn 6)

- **utterance**: Copy, carry on. Nothing else for now.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A926 `D00275.t01` (test, turn 1)

- **utterance**: Go ahead and patrol Zone S (also known as sector sierra).
- **step**: ADD task patrol @ Z-S (declares Z-S)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A927 `D00278.t02` (test, turn 2)

- **utterance**: Call the police to Delta Field.
- **step**: UNSUPPORTED action 'call the police to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A928 `D00486.t05` (test, turn 5)

- **utterance**: Evacuate Sea Bridge.
- **step**: UNSUPPORTED action 'evacuate'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A929 `D00487.t04` (test, turn 4)

- **utterance**: One more thing - look for Cable Mast.
- **step**: ADD task search @ S-CABLE (declares S-CABLE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A930 `D00694.t01` (test, turn 1)

- **utterance**: Go ahead and examine Zone X.
- **step**: ADD task inspect @ Z-X (declares Z-X)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A931 `D00695.t05` (test, turn 5)

- **utterance**: Please paint Customs House right away.
- **step**: UNSUPPORTED action 'paint'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unsupported', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A932 `D00697.t06` (test, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A933 `D00904.t01` (test, turn 1)

- **utterance**: Sector 36: map.
- **step**: ADD task survey @ Z-36 (declares Z-36)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A934 `D00905.t01` (test, turn 1)

- **utterance**: Next up, Sector 32 (also known as the thirty-two) needs a patrol.
- **step**: ADD task patrol @ Z-32 (declares Z-32)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A935 `D00905.t03` (test, turn 3)

- **utterance**: Copy, carry on. Stand by.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A936 `D00906.t03` (test, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A937 `D01115.t04` (test, turn 4)

- **utterance**: Sweep Salt Works.
- **step**: ADD task survey @ S-SALT-WORKS (declares S-SALT-WORKS)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A938 `D01116.t05` (test, turn 5)

- **utterance**: Paint Steel Mill.
- **step**: UNSUPPORTED action 'paint'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A939 `D01118.t02` (test, turn 2)

- **utterance**: Can you land on Zone U?
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported', 'ood_pattern'] hard_sets=['hard_unsupported', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A940 `D01118.t04` (test, turn 4)

- **utterance**: Go ahead and scan Old Quarry (also known as the pit).
- **step**: ADD task survey @ S-OLD-QUARRY (declares S-OLD-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A941 `D00022.t04` (train, turn 4)

- **utterance**: East Depot: search.
- **step**: ADD task search @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A942 `D00023.t01` (train, turn 1)

- **utterance**: Search Paddock Area.
- **step**: ADD task search @ Z-PADDOCK (declares Z-PADDOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A943 `D00108.t01` (train, turn 1)

- **utterance**: I want you to monitor Sector 4.
- **step**: ADD task monitor @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A944 `D00193.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A945 `D00234.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A946 `D00236.t05` (train, turn 5)

- **utterance**: Deploy the ground robots to Brick Hangar.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A947 `D00320.t01` (train, turn 1)

- **utterance**: I want you to scan Sector 2.
- **step**: ADD task survey @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A948 `D00403.t05` (train, turn 5)

- **utterance**: Refuel at Old Mill.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A949 `D00444.t04` (train, turn 4)

- **utterance**: Brick Hangar: survey.
- **step**: ADD task survey @ S-BRICK (declares S-BRICK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A950 `D00529.t05` (train, turn 5)

- **utterance**: Refuel at North Tower.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A951 `D00653.t01` (train, turn 1)

- **utterance**: Marsh Area: check.
- **step**: ADD task inspect @ Z-MARSH (declares Z-MARSH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A952 `D00656.t01` (train, turn 1)

- **utterance**: Sector 4: inspect.
- **step**: ADD task inspect @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A953 `D00656.t06` (train, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A954 `D00821.t03` (train, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A955 `D00863.t04` (train, turn 4)

- **utterance**: I want you to survey Rail Yard.
- **step**: ADD task survey @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A956 `D00946.t04` (train, turn 4)

- **utterance**: Also, patrol North Tower (also known as the tower).
- **step**: ADD task patrol @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A957 `D00948.t03` (train, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A958 `D01031.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A959 `D01034.t01` (train, turn 1)

- **utterance**: Also, monitor Sector 6.
- **step**: ADD task monitor @ Z-6 (declares Z-6)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A960 `D01075.t04` (train, turn 4)

- **utterance**: Grain Silo: watch.
- **step**: ADD task monitor @ S-GRAIN-SILO (declares S-GRAIN-SILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

## Self-consistency repeats (answer blind; do not look up part A)

### R001 `D00891.t03` (test, turn 3)

- **utterance**: The first one.
- **step**: ANSWER 'the first one' -> MODIFY T-1 target -> Z-37 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R002 `D01201.t04` (dev, turn 4)

- **utterance**: Chapel Tower: watch.
- **step**: ADD task monitor @ S-CHAPEL (declares S-CHAPEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R003 `D00904.t01` (test, turn 1)

- **utterance**: Sector 36: map.
- **step**: ADD task survey @ Z-36 (declares Z-36)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R004 `D00589.t02` (train, turn 2)

- **utterance**: I want you to check Stone Bridge.
- **step**: ADD task inspect @ S-STONE
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R005 `D01219.t04` (train, turn 4)

- **utterance**: Please fly to Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R006 `D00981.t04` (dev, turn 4)

- **utterance**: Make the Ferry Terminal monitoring the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the Ferry Terminal monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R007 `D00881.t03` (train, turn 3)

- **utterance**: Please check Marsh Area.
- **step**: ADD task inspect @ Z-MARSH
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R008 `D00265.t01` (test, turn 1)

- **utterance**: One more thing - circle Sector 34 from 09:00 to 09:30.
- **step**: ADD task patrol @ Z-34 (declares Z-34) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R009 `D00421.t04` (train, turn 4)

- **utterance**: Route Red (also known as the red corridor): enter.
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R010 `D00829.t05` (train, turn 5)

- **utterance**: Actually, make the Route Gold tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Gold tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R011 `D00058.t03` (test, turn 3)

- **utterance**: Do the Old Quarry inspection only once the Lagoon Area survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R012 `D00639.t06` (train, turn 6)

- **utterance**: Move that one to Sector 5.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R013 `D00287.t02` (test, turn 2)

- **utterance**: One more thing - search Sea Bridge from 09:00 to 09:30.
- **step**: ADD task search @ S-SEA (declares S-SEA) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R014 `D00497.t04` (test, turn 4)

- **utterance**: Be advised: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R015 `D00162.t03` (dev, turn 3)

- **utterance**: I want you to search Sector 24.
- **step**: ADD task search @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R016 `D00687.t07` (test, turn 7)

- **utterance**: Actually, mark the Zone T inspection p2.
- **step**: MODIFY T-1 level=2 (ref 'the Zone T inspection')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R017 `D00061.t02` (test, turn 2)

- **utterance**: Give the Sector 33 monitoring to UAV-11; it has camera and thermal.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R018 `D00344.t07` (dev, turn 7)

- **utterance**: Ridge Station.
- **step**: ANSWER 'Ridge Station' -> MODIFY T-3 target -> Z-R (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R019 `D00108.t01` (train, turn 1)

- **utterance**: I want you to monitor Sector 4.
- **step**: ADD task monitor @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R020 `D01024.t04` (train, turn 4)

- **utterance**: Do the Sector 4 monitoring only after the South Bridge inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R021 `D00046.t04` (test, turn 4)

- **utterance**: Waive that restriction and proceed to Zone V for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-V window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R022 `D01129.t05` (test, turn 5)

- **utterance**: Set the Sector 37 search priority level 3 now.
- **step**: MODIFY T-3 level=3 (ref 'the Sector 37 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R023 `D00138.t02` (dev, turn 2)

- **utterance**: Search Weir Station.
- **step**: ADD task search @ S-WEIR (declares S-WEIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R024 `D01070.t04` (train, turn 4)

- **utterance**: Avoid Paddock Area.
- **step**: ADD constraint avoid_zone @ Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R025 `D00659.t13` (train, turn 13)

- **utterance**: Actually, make that the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R026 `D00167.t05` (dev, turn 5)

- **utterance**: Also, patrol Sector 25 as a backup.
- **step**: ADD task patrol @ Z-25 role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R027 `D01152.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Vineyard Area monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R028 `D00586.t05` (dev, turn 5)

- **utterance**: I want you to watch Heath Area as backup.
- **step**: ADD task monitor @ Z-HEATH role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R029 `D00252.t05` (test, turn 5)

- **utterance**: Drop the Sea Bridge monitoring.
- **step**: REMOVE T-2 (ref 'the Sea Bridge monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R030 `D00082.t02` (test, turn 2)

- **utterance**: Delta Field: watch.
- **step**: ADD task monitor @ Z-DELTA (declares Z-DELTA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R031 `D00501.t01` (test, turn 1)

- **utterance**: Sector 37: patrol.
- **step**: ADD task patrol @ Z-37 (declares Z-37)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R032 `D00962.t05` (train, turn 5)

- **utterance**: Drop the Sector 1 monitoring.
- **step**: REMOVE T-1 (ref 'the Sector 1 monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R033 `D00883.t01` (test, turn 1)

- **utterance**: There is a new structure called Cliff Station.
- **step**: DECLARE entity S-CLIFF (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R034 `D00435.t06` (train, turn 6)

- **utterance**: Make the Zone G inspection the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone G inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R035 `D00060.t03` (test, turn 3)

- **utterance**: Assign UAV-12 with camera to it.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R036 `D00673.t02` (test, turn 2)

- **utterance**: Go ahead and monitor Airship Hangar.
- **step**: ADD task monitor @ S-AIRSHIP
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R037 `D01166.t02` (train, turn 2)

- **utterance**: Deliver the medical kit to Waypoint Seven.
- **step**: ADD task deliver @ W-SEVEN (declares W-SEVEN) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R038 `D00396.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Zone F survey.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R039 `D01190.t03` (dev, turn 3)

- **utterance**: Watch Lakeshore Field and put it first.
- **step**: ADD task monitor @ Z-LAKESHORE (declares Z-LAKESHORE) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R040 `D00565.t02` (dev, turn 2)

- **utterance**: Use UAV-7 (camera and thermal) for the Lakeshore Field monitoring.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R041 `D00070.t09` (test, turn 9)

- **utterance**: Override that restriction; enter Zone V for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-V window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=['hard_long_context']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R042 `D00348.t03` (dev, turn 3)

- **utterance**: Keep the Sector 25 search by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R043 `D01057.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Zone E.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R044 `D00817.t04` (train, turn 4)

- **utterance**: Please check Timber Warehouse.
- **step**: ADD task inspect @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R045 `D00177.t05` (train, turn 5)

- **utterance**: Search Rail Yard and check Timber Warehouse.
- **step**: ADD task search @ S-RAIL-YARD (declares S-RAIL-YARD) ; ADD task inspect @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R046 `D00946.t04` (train, turn 4)

- **utterance**: Also, patrol North Tower (also known as the tower).
- **step**: ADD task patrol @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R047 `D00661.t06` (train, turn 6)

- **utterance**: Forget it, cancel the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R048 `D00815.t05` (train, turn 5)

- **utterance**: Drop the Zone D survey.
- **step**: REMOVE T-1 (ref 'the Zone D survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R049 `D00600.t01` (train, turn 1)

- **utterance**: Patrol Meadow Area for 10 minutes.
- **step**: ADD task patrol @ Z-MEADOW (declares Z-MEADOW) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R050 `D00001.t02` (train, turn 2)

- **utterance**: Also, inspect South Bridge.
- **step**: ADD task inspect @ S-SOUTH
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R051 `D00212.t02` (train, turn 2)

- **utterance**: Important: do not enter Zone C.
- **step**: ADD constraint avoid_zone @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R052 `D00692.t01` (test, turn 1)

- **utterance**: Look for Prairie Field.
- **step**: ADD task search @ Z-PRAIRIE (declares Z-PRAIRIE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R053 `D00500.t04` (test, turn 4)

- **utterance**: Zone T is south of Zone S.
- **step**: ADD relation Z-T south_of Z-S
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R054 `D00486.t05` (test, turn 5)

- **utterance**: Evacuate Sea Bridge.
- **step**: UNSUPPORTED action 'evacuate'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R055 `D00557.t03` (dev, turn 3)

- **utterance**: Do the Zone P inspection from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R056 `D00167.t04` (dev, turn 4)

- **utterance**: On second thought, move the Zone M patrol to Sector 25.
- **step**: MODIFY T-2 target -> Z-25 (ref 'the Zone M patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R057 `D00675.t01` (test, turn 1)

- **utterance**: Go ahead and keep an eye on Prairie Field.
- **step**: ADD task monitor @ Z-PRAIRIE (declares Z-PRAIRIE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R058 `D00668.t02` (train, turn 2)

- **utterance**: I want you to search Zone F.
- **step**: ADD task search @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R059 `D00453.t04` (train, turn 4)

- **utterance**: No flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R060 `D00125.t01` (train, turn 1)

- **utterance**: Zone J: check.
- **step**: ADD task inspect @ Z-J (declares Z-J)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R061 `D01245.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Orchard Field for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-ORCHARD window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R062 `D01219.t03` (train, turn 3)

- **utterance**: Watch Plaza Sector as backup.
- **step**: ADD task monitor @ Z-PLAZA (declares Z-PLAZA) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R063 `D00580.t06` (dev, turn 6)

- **utterance**: Do it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R064 `D00780.t05` (dev, turn 5)

- **utterance**: Land on Tram Depot.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R065 `D00459.t01` (train, turn 1)

- **utterance**: Please patrol Meadow Area.
- **step**: ADD task patrol @ Z-MEADOW (declares Z-MEADOW)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R066 `D00225.t05` (train, turn 5)

- **utterance**: Actually, make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R067 `D00462.t03` (test, turn 3)

- **utterance**: Make this one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R068 `D00934.t06` (train, turn 6)

- **utterance**: Move that one to Sector 5.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R069 `D00793.t01` (dev, turn 1)

- **utterance**: Patrol Sector 21 and put it first.
- **step**: ADD task patrol @ Z-21 (declares Z-21) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R070 `D00320.t01` (train, turn 1)

- **utterance**: I want you to scan Sector 2.
- **step**: ADD task survey @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R071 `D01248.t02` (train, turn 2)

- **utterance**: Also, watch Fuel Depot.
- **step**: ADD task monitor @ S-FUEL (declares S-FUEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R072 `D00043.t02` (test, turn 2)

- **utterance**: Please inspect Tide Gate.
- **step**: ADD task inspect @ S-TIDE-GATE
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R073 `D00094.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Sector 6.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R074 `D01011.t03` (train, turn 3)

- **utterance**: Please enter Zone F for 30 seconds.
- **step**: ADD task traverse @ Z-F window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R075 `D00683.t04` (test, turn 4)

- **utterance**: That runs for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R076 `D00476.t01` (test, turn 1)

- **utterance**: Make Sector 36 the top priority - watch it.
- **step**: ADD task monitor @ Z-36 (declares Z-36) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R077 `D00336.t03` (dev, turn 3)

- **utterance**: Make that one the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R078 `D00156.t13` (dev, turn 13)

- **utterance**: Actually, make it the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R079 `D00290.t03` (test, turn 3)

- **utterance**: Prairie Field is north of Lagoon Area.
- **step**: ADD relation Z-PRAIRIE north_of Z-LAGOON
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R080 `D01106.t05` (test, turn 5)

- **utterance**: Mark that one the next priority now.
- **step**: MODIFY T-2 rank=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R081 `D00062.t03` (test, turn 3)

- **utterance**: Note that Relay Area lies within Sector 33.
- **step**: ADD relation Z-RELAY inside Z-33
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R082 `D00267.t01` (test, turn 1)

- **utterance**: Circle Relay Area and make it the main target.
- **step**: ADD task patrol @ Z-RELAY (declares Z-RELAY) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R083 `D01129.t04` (test, turn 4)

- **utterance**: Actually, set this one p2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R084 `D00555.t01` (dev, turn 1)

- **utterance**: Check Zone M and patrol Zone N.
- **step**: ADD task inspect @ Z-M (declares Z-M) ; ADD task patrol @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R085 `D00456.t06` (train, turn 6)

- **utterance**: Make the Sector 2 monitoring the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Sector 2 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R086 `D00056.t04` (test, turn 4)

- **utterance**: Set the Hilltop Hangar monitoring number one now.
- **step**: MODIFY T-2 rank=1 (ref 'the Hilltop Hangar monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R087 `D00012.t02` (train, turn 2)

- **utterance**: Rail Yard: monitor.
- **step**: ADD task monitor @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R088 `D01143.t01` (train, turn 1)

- **utterance**: Monitor Zone D and patrol Sector 2.
- **step**: ADD task monitor @ Z-D (declares Z-D) ; ADD task patrol @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R089 `D00969.t01` (dev, turn 1)

- **utterance**: I want you to search Reservoir Field.
- **step**: ADD task search @ Z-RESERVOIR (declares Z-RESERVOIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R090 `D00923.t06` (test, turn 6)

- **utterance**: Please cancel the Zone Y monitoring entirely.
- **step**: REMOVE T-2 (ref 'the Zone Y monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R091 `D00547.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the top priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R092 `D00898.t04` (test, turn 4)

- **utterance**: Sequence: the Reactor Building inspection, then the Zone Z survey after it.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R093 `D00713.t04` (test, turn 4)

- **utterance**: Redirect the Zone S patrol to Zone W.
- **step**: MODIFY T-2 target -> Z-W (ref 'the Zone S patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R094 `D00707.t06` (test, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=['hard_temporal', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R095 `D00141.t01` (dev, turn 1)

- **utterance**: Watch Terrace Sector; treat it as the top priority.
- **step**: ADD task monitor @ Z-TERRACE (declares Z-TERRACE) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R096 `D00164.t04` (dev, turn 4)

- **utterance**: Sector 22 is south of Heath Area.
- **step**: ADD relation Z-22 south_of Z-HEATH
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

