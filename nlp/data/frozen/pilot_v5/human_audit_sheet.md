# Human audit sheet

- seed: 0; per (family, split) cell: 20; items: 369; self-consistency repeats: 37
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
- declaration_and_alias / test: 4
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

- **utterance**: Search Zone N and patrol Sector 28.
- **step**: ADD task search @ Z-N (declares Z-N) ; ADD task patrol @ Z-28 (declares Z-28)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A002 `D00051.t02` (dev, turn 2)

- **utterance**: Move that one to Reservoir Field.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A003 `D00051.t03` (dev, turn 3)

- **utterance**: The first one.
- **step**: ANSWER 'the first one' -> MODIFY T-1 target -> Z-RESERVOIR (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A004 `D00051.t04` (dev, turn 4)

- **utterance**: Make the other one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A005 `D00051.t05` (dev, turn 5)

- **utterance**: Watch Dairy Barn, then check Beacon Mast.
- **step**: ADD task monitor @ S-DAIRY-BARN (declares S-DAIRY-BARN) ; ADD task inspect @ S-BEACON (declares S-BEACON)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A006 `D00051.t06` (dev, turn 6)

- **utterance**: On second thought, move that one to Hillside Area.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A007 `D00051.t07` (dev, turn 7)

- **utterance**: I mean the Dairy Barn monitoring.
- **step**: ANSWER 'the Dairy Barn monitoring' -> MODIFY T-3 target -> Z-HILLSIDE (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A008 `D00019.t01` (test, turn 1)

- **utterance**: Inspect Crater Sector and patrol Sector 35.
- **step**: ADD task inspect @ Z-CRATER (declares Z-CRATER) ; ADD task patrol @ Z-35 (declares Z-35)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=['hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A009 `D00019.t02` (test, turn 2)

- **utterance**: On second thought, move that one to Zone T.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=['hard_coreference_ambiguity']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A010 `D00019.t03` (test, turn 3)

- **utterance**: I mean T-1.
- **step**: ANSWER 'T-1' -> MODIFY T-1 target -> Z-T (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A011 `D00019.t04` (test, turn 4)

- **utterance**: Make the other one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A012 `D00019.t05` (test, turn 5)

- **utterance**: Check Mine Depot and inspect Hilltop Hangar.
- **step**: ADD task inspect @ S-MINE (declares S-MINE) ; ADD task inspect @ S-HILLTOP (declares S-HILLTOP)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=['hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A013 `D00019.t06` (test, turn 6)

- **utterance**: Move that one to Sector 37.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=['hard_coreference_ambiguity']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A014 `D00019.t07` (test, turn 7)

- **utterance**: I mean the Mine Depot inspection.
- **step**: ANSWER 'the Mine Depot inspection' -> MODIFY T-3 target -> Z-37 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A015 `D00003.t01` (train, turn 1)

- **utterance**: Check Orchard Field, then patrol Sector 3.
- **step**: ADD task inspect @ Z-ORCHARD (declares Z-ORCHARD) ; ADD task patrol @ Z-3 (declares Z-3)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A016 `D00003.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Zone I.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A017 `D00003.t03` (train, turn 3)

- **utterance**: The Sector 3 patrol.
- **step**: ANSWER 'the Sector 3 patrol' -> MODIFY T-2 target -> Z-I (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A018 `D00003.t04` (train, turn 4)

- **utterance**: Actually, make the other one the top priority.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A019 `D00003.t05` (train, turn 5)

- **utterance**: Check Grain Silo, then check East Depot.
- **step**: ADD task inspect @ S-GRAIN-SILO (declares S-GRAIN-SILO) ; ADD task inspect @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A020 `D00003.t06` (train, turn 6)

- **utterance**: Move that one to Sector 5.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A021 `D00003.t07` (train, turn 7)

- **utterance**: T-3.
- **step**: ANSWER 'T-3' -> MODIFY T-3 target -> Z-5 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A022 `D00035.t01` (train, turn 1)

- **utterance**: Patrol Vineyard Area and patrol Paddock Area.
- **step**: ADD task patrol @ Z-VINEYARD (declares Z-VINEYARD) ; ADD task patrol @ Z-PADDOCK (declares Z-PADDOCK)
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

- **utterance**: I mean T-2.
- **step**: ANSWER 'T-2' -> MODIFY T-2 target -> Z-J (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A025 `D00035.t04` (train, turn 4)

- **utterance**: Make the other one the highest priority now.
- **step**: MODIFY T-1 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A026 `D00035.t05` (train, turn 5)

- **utterance**: Check Rail Yard and inspect Fuel Depot.
- **step**: ADD task inspect @ S-RAIL-YARD (declares S-RAIL-YARD) ; ADD task inspect @ S-FUEL (declares S-FUEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A027 `D00035.t06` (train, turn 6)

- **utterance**: On second thought, move that one to Sector 4.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A028 `D00035.t07` (train, turn 7)

- **utterance**: T-3.
- **step**: ANSWER 'T-3' -> MODIFY T-3 target -> Z-4 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A029 `D00048.t01` (dev, turn 1)

- **utterance**: Search Sector 24.
- **step**: ADD task search @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A030 `D00048.t02` (dev, turn 2)

- **utterance**: I want you to patrol Quarry Depot.
- **step**: ADD task patrol @ S-QUARRY (declares S-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A031 `D00048.t03` (dev, turn 3)

- **utterance**: Make that the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A032 `D00048.t04` (dev, turn 4)

- **utterance**: Move the Sector 24 search to Zone K (also known as sector kilo).
- **step**: MODIFY T-1 target -> Z-K (ref 'the Sector 24 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A033 `D00048.t05` (dev, turn 5)

- **utterance**: Drop the Quarry Depot patrol.
- **step**: REMOVE T-2 (ref 'the Quarry Depot patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A034 `D00016.t01` (test, turn 1)

- **utterance**: Please search Sector 31.
- **step**: ADD task search @ Z-31 (declares Z-31)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A035 `D00016.t02` (test, turn 2)

- **utterance**: I want you to patrol Hilltop Hangar.
- **step**: ADD task patrol @ S-HILLTOP (declares S-HILLTOP)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A036 `D00016.t03` (test, turn 3)

- **utterance**: Make that one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A037 `D00016.t04` (test, turn 4)

- **utterance**: On second thought, move the Sector 31 search to Zone Y.
- **step**: MODIFY T-1 target -> Z-Y (ref 'the Sector 31 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A038 `D00016.t05` (test, turn 5)

- **utterance**: Forget it, drop the Hilltop Hangar patrol.
- **step**: REMOVE T-2 (ref 'the Hilltop Hangar patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A039 `D00000.t01` (train, turn 1)

- **utterance**: Sector 2: search.
- **step**: ADD task search @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A040 `D00000.t02` (train, turn 2)

- **utterance**: Survey Pump House.
- **step**: ADD task survey @ S-PUMP-HOUSE (declares S-PUMP-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A041 `D00000.t03` (train, turn 3)

- **utterance**: Make that the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A042 `D00000.t04` (train, turn 4)

- **utterance**: On second thought, move the Sector 2 search to Sector 6.
- **step**: MODIFY T-1 target -> Z-6 (ref 'the Sector 2 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A043 `D00000.t05` (train, turn 5)

- **utterance**: Cancel the Pump House survey.
- **step**: REMOVE T-2 (ref 'the Pump House survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A044 `D00032.t01` (train, turn 1)

- **utterance**: I want you to search Zone D.
- **step**: ADD task search @ Z-D (declares Z-D)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A045 `D00032.t02` (train, turn 2)

- **utterance**: Search Timber Warehouse.
- **step**: ADD task search @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A046 `D00032.t03` (train, turn 3)

- **utterance**: Make it the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A047 `D00032.t04` (train, turn 4)

- **utterance**: Move the Zone D search to Zone J.
- **step**: MODIFY T-1 target -> Z-J (ref 'the Zone D search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A048 `D00032.t05` (train, turn 5)

- **utterance**: Forget it, drop the Timber Warehouse search.
- **step**: REMOVE T-2 (ref 'the Timber Warehouse search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A049 `D00050.t01` (dev, turn 1)

- **utterance**: Inspect Sector 22.
- **step**: ADD task inspect @ Z-22 (declares Z-22)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A050 `D00050.t02` (dev, turn 2)

- **utterance**: Important: do not enter Lakeshore Field.
- **step**: ADD constraint avoid_zone @ Z-LAKESHORE
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A051 `D00050.t03` (dev, turn 3)

- **utterance**: Fly to Lakeshore Field for 30 seconds.
- **step**: ADD task traverse @ Z-LAKESHORE window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A052 `D00050.t04` (dev, turn 4)

- **utterance**: Override that restriction and fly to Lakeshore Field for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-LAKESHORE window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A053 `D00018.t01` (test, turn 1)

- **utterance**: Next up, Glacier Sector needs a survey.
- **step**: ADD task survey @ Z-GLACIER (declares Z-GLACIER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A054 `D00018.t02` (test, turn 2)

- **utterance**: Rule for today: avoid Sector 37.
- **step**: ADD constraint avoid_zone @ Z-37
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A055 `D00018.t03` (test, turn 3)

- **utterance**: Go ahead and enter Sector 37 for 30 seconds.
- **step**: ADD task traverse @ Z-37 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A056 `D00018.t04` (test, turn 4)

- **utterance**: I am overriding that restriction: fly to Sector 37 for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-37 window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A057 `D00002.t01` (train, turn 1)

- **utterance**: Also, patrol Sector 5.
- **step**: ADD task patrol @ Z-5 (declares Z-5)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A058 `D00002.t02` (train, turn 2)

- **utterance**: Do not enter Zone G.
- **step**: ADD constraint avoid_zone @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A059 `D00002.t03` (train, turn 3)

- **utterance**: Fly to Zone G for 30 seconds.
- **step**: ADD task traverse @ Z-G window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A060 `D00002.t04` (train, turn 4)

- **utterance**: Override that restriction and fly to Zone G for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-G window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A061 `D00034.t01` (train, turn 1)

- **utterance**: I want you to watch Zone J.
- **step**: ADD task monitor @ Z-J (declares Z-J)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A062 `D00034.t02` (train, turn 2)

- **utterance**: Important: do not enter Paddock Area.
- **step**: ADD constraint avoid_zone @ Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A063 `D00034.t03` (train, turn 3)

- **utterance**: Please enter Paddock Area for 30 seconds.
- **step**: ADD task traverse @ Z-PADDOCK window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A064 `D00034.t04` (train, turn 4)

- **utterance**: Override that restriction; fly to Paddock Area for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-PADDOCK window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A065 `D00049.t01` (dev, turn 1)

- **utterance**: There is a new structure called Canal Lock.
- **step**: DECLARE entity S-CANAL-LOCK (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A066 `D00049.t02` (dev, turn 2)

- **utterance**: Please search Canal Lock.
- **step**: ADD task search @ S-CANAL-LOCK
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A067 `D00049.t03` (dev, turn 3)

- **utterance**: Also, check Zone P as backup.
- **step**: ADD task inspect @ Z-P (declares Z-P) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A068 `D00049.t04` (dev, turn 4)

- **utterance**: Fly to Route Amber (also known as the amber corridor).
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A069 `D00049.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A070 `D00017.t01` (test, turn 1)

- **utterance**: Register a new structure named Old Quarry (also known as the pit).
- **step**: DECLARE entity S-OLD-QUARRY (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A071 `D00017.t02` (test, turn 2)

- **utterance**: Old Quarry, search it.
- **step**: ADD task search @ S-OLD-QUARRY
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A072 `D00017.t03` (test, turn 3)

- **utterance**: Sector 35, patrol it as backup.
- **step**: ADD task patrol @ Z-35 (declares Z-35) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A073 `D00017.t04` (test, turn 4)

- **utterance**: Actually, make the pit the highest priority.
- **step**: MODIFY T-1 rank=1 (ref 'the pit')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A074 `D00001.t01` (train, turn 1)

- **utterance**: There is a new structure called Old Mill.
- **step**: DECLARE entity S-OLD-MILL (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A075 `D00001.t02` (train, turn 2)

- **utterance**: Old Mill: watch.
- **step**: ADD task monitor @ S-OLD-MILL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A076 `D00001.t03` (train, turn 3)

- **utterance**: Search Zone G as backup.
- **step**: ADD task search @ Z-G (declares Z-G) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A077 `D00001.t04` (train, turn 4)

- **utterance**: Please enter Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A078 `D00001.t05` (train, turn 5)

- **utterance**: Make the red corridor the highest priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A079 `D00033.t01` (train, turn 1)

- **utterance**: Add a new structure called Signal Mast.
- **step**: DECLARE entity S-SIGNAL (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A080 `D00033.t02` (train, turn 2)

- **utterance**: I want you to search Signal Mast.
- **step**: ADD task search @ S-SIGNAL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A081 `D00033.t03` (train, turn 3)

- **utterance**: I want you to patrol Sector 4 as backup.
- **step**: ADD task patrol @ Z-4 (declares Z-4) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A082 `D00033.t04` (train, turn 4)

- **utterance**: Please fly to Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A083 `D00033.t05` (train, turn 5)

- **utterance**: Make the red corridor the top priority.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A084 `D00054.t01` (dev, turn 1)

- **utterance**: Please search Sector 23.
- **step**: ADD task search @ Z-23 (declares Z-23)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A085 `D00054.t02` (dev, turn 2)

- **utterance**: Please check River Bridge.
- **step**: ADD task inspect @ S-RIVER (declares S-RIVER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A086 `D00054.t03` (dev, turn 3)

- **utterance**: Start the River Bridge inspection after the Sector 23 search.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A087 `D00054.t04` (dev, turn 4)

- **utterance**: Do the Sector 23 search only after the River Bridge inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A088 `D00054.t05` (dev, turn 5)

- **utterance**: Forget it, cancel the Sector 23 search.
- **step**: REMOVE T-1 (ref 'the Sector 23 search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A089 `D00022.t01` (test, turn 1)

- **utterance**: One more thing - scan Relay Area.
- **step**: ADD task survey @ Z-RELAY (declares Z-RELAY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A090 `D00022.t02` (test, turn 2)

- **utterance**: Go ahead and inspect Steel Mill.
- **step**: ADD task inspect @ S-STEEL-MILL (declares S-STEEL-MILL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A091 `D00022.t03` (test, turn 3)

- **utterance**: Hold the Steel Mill inspection until after the Relay Area survey is done.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A092 `D00022.t04` (test, turn 4)

- **utterance**: Hold the Relay Area survey until after the Steel Mill inspection is done.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A093 `D00022.t05` (test, turn 5)

- **utterance**: Let us cancel the Relay Area survey then.
- **step**: REMOVE T-1 (ref 'the Relay Area survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A094 `D00006.t01` (train, turn 1)

- **utterance**: Sector 2: monitor.
- **step**: ADD task monitor @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A095 `D00006.t02` (train, turn 2)

- **utterance**: Water Plant: inspect.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A096 `D00006.t03` (train, turn 3)

- **utterance**: Start the Water Plant inspection after the Sector 2 monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A097 `D00006.t04` (train, turn 4)

- **utterance**: Start the Sector 2 monitoring after the Water Plant inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A098 `D00006.t05` (train, turn 5)

- **utterance**: Drop the Sector 2 monitoring.
- **step**: REMOVE T-1 (ref 'the Sector 2 monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A099 `D00038.t01` (train, turn 1)

- **utterance**: I want you to watch Basin Field.
- **step**: ADD task monitor @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A100 `D00038.t02` (train, turn 2)

- **utterance**: I want you to check South Bridge.
- **step**: ADD task inspect @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A101 `D00038.t03` (train, turn 3)

- **utterance**: Do the South Bridge inspection only after the Basin Field monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A102 `D00038.t04` (train, turn 4)

- **utterance**: Start the Basin Field monitoring after the South Bridge inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A103 `D00038.t05` (train, turn 5)

- **utterance**: Drop the Basin Field monitoring.
- **step**: REMOVE T-1 (ref 'the Basin Field monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A104 `D00058.t01` (dev, turn 1)

- **utterance**: Inspect Sector 25 and put it first.
- **step**: ADD task inspect @ Z-25 (declares Z-25) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A105 `D00058.t02` (dev, turn 2)

- **utterance**: I want you to scan Weir Station.
- **step**: ADD task survey @ S-WEIR (declares S-WEIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A106 `D00058.t03` (dev, turn 3)

- **utterance**: Make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A107 `D00058.t04` (dev, turn 4)

- **utterance**: Important: do not enter Zone R.
- **step**: ADD constraint avoid_zone @ Z-R
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A108 `D00058.t05` (dev, turn 5)

- **utterance**: Please fly to Slate Corridor as a backup.
- **step**: ADD task traverse @ R-SLATE (declares R-SLATE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A109 `D00058.t06` (dev, turn 6)

- **utterance**: On second thought, move the Weir Station survey to Lakeshore Field.
- **step**: MODIFY T-2 target -> Z-LAKESHORE (ref 'the Weir Station survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A110 `D00058.t07` (dev, turn 7)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A111 `D00058.t08` (dev, turn 8)

- **utterance**: Please enter Zone R.
- **step**: ADD task traverse @ Z-R
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A112 `D00058.t09` (dev, turn 9)

- **utterance**: Override that restriction and fly to Zone R for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-R window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A113 `D00058.t10` (dev, turn 10)

- **utterance**: Cancel the Sector 25 inspection.
- **step**: REMOVE T-1 (ref 'the Sector 25 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A114 `D00058.t11` (dev, turn 11)

- **utterance**: Make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A115 `D00058.t12` (dev, turn 12)

- **utterance**: Also, hover Waypoint November.
- **step**: ADD task hold @ W-NOVEMBER (declares W-NOVEMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A116 `D00058.t13` (dev, turn 13)

- **utterance**: Make it the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A117 `D00026.t01` (test, turn 1)

- **utterance**: Take a look at Sector 33 and put it first.
- **step**: ADD task inspect @ Z-33 (declares Z-33) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A118 `D00026.t02` (test, turn 2)

- **utterance**: Please circle Salt Works.
- **step**: ADD task patrol @ S-SALT-WORKS (declares S-SALT-WORKS)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A119 `D00026.t03` (test, turn 3)

- **utterance**: Actually, mark it number one.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A120 `D00026.t04` (test, turn 4)

- **utterance**: Keep out of Zone X.
- **step**: ADD constraint avoid_zone @ Z-X
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A121 `D00026.t05` (test, turn 5)

- **utterance**: Please proceed to Jade Corridor as reserve.
- **step**: ADD task traverse @ R-JADE (declares R-JADE) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A122 `D00026.t06` (test, turn 6)

- **utterance**: On second thought, relocate the Salt Works patrol to Glacier Sector.
- **step**: MODIFY T-2 target -> Z-GLACIER (ref 'the Salt Works patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A123 `D00026.t07` (test, turn 7)

- **utterance**: Copy, carry on.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A124 `D00026.t08` (test, turn 8)

- **utterance**: Please head to Zone X.
- **step**: ADD task traverse @ Z-X
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A125 `D00026.t09` (test, turn 9)

- **utterance**: Waive that restriction; proceed to Zone X for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-X window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A126 `D00026.t10` (test, turn 10)

- **utterance**: Forget it, abort the Sector 33 inspection.
- **step**: REMOVE T-1 (ref 'the Sector 33 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A127 `D00026.t11` (test, turn 11)

- **utterance**: Mark the other one the last priority now.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_priority', 'hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A128 `D00026.t12` (test, turn 12)

- **utterance**: Please loiter Waypoint Sierra.
- **step**: ADD task hold @ W-SIERRA (declares W-SIERRA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A129 `D00026.t13` (test, turn 13)

- **utterance**: Set it the last priority.
- **step**: MODIFY T-5 rank=last (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_priority', 'hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A130 `D00010.t02` (train, turn 2)

- **utterance**: Also, search Clock Tower.
- **step**: ADD task search @ S-CLOCK (declares S-CLOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A131 `D00010.t03` (train, turn 3)

- **utterance**: Actually, make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A132 `D00010.t04` (train, turn 4)

- **utterance**: Do not enter Zone G.
- **step**: ADD constraint avoid_zone @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A133 `D00010.t05` (train, turn 5)

- **utterance**: I want you to enter Copper Corridor as a backup.
- **step**: ADD task traverse @ R-COPPER (declares R-COPPER) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A134 `D00010.t08` (train, turn 8)

- **utterance**: Also, fly to Zone G.
- **step**: ADD task traverse @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A135 `D00010.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Zone G for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-G window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A136 `D00010.t10` (train, turn 10)

- **utterance**: Forget it, cancel the Zone C search.
- **step**: REMOVE T-1 (ref 'the Zone C search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A137 `D00010.t11` (train, turn 11)

- **utterance**: Make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A138 `D00010.t12` (train, turn 12)

- **utterance**: Also, hold Waypoint Eight.
- **step**: ADD task hold @ W-EIGHT (declares W-EIGHT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A139 `D00010.t13` (train, turn 13)

- **utterance**: Make this one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A140 `D00042.t01` (train, turn 1)

- **utterance**: Check Basin Field and put it first.
- **step**: ADD task inspect @ Z-BASIN (declares Z-BASIN) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A141 `D00042.t03` (train, turn 3)

- **utterance**: Actually, make this one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A142 `D00042.t04` (train, turn 4)

- **utterance**: Important: avoid Sector 6.
- **step**: ADD constraint avoid_zone @ Z-6
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A143 `D00042.t05` (train, turn 5)

- **utterance**: Enter Route Pink as backup.
- **step**: ADD task traverse @ R-PINK (declares R-PINK) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A144 `D00042.t07` (train, turn 7)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A145 `D00042.t08` (train, turn 8)

- **utterance**: Also, fly to Sector 6.
- **step**: ADD task traverse @ Z-6
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A146 `D00042.t09` (train, turn 9)

- **utterance**: Override that restriction and enter Sector 6 for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-6 window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A147 `D00042.t10` (train, turn 10)

- **utterance**: Forget it, drop the Basin Field inspection.
- **step**: REMOVE T-1 (ref 'the Basin Field inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A148 `D00042.t12` (train, turn 12)

- **utterance**: I want you to hover Waypoint One.
- **step**: ADD task hold @ W-ONE (declares W-ONE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A149 `D00042.t13` (train, turn 13)

- **utterance**: Actually, make this one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A150 `D00061.t01` (dev, turn 1)

- **utterance**: Search Zone P and put it first.
- **step**: ADD task search @ Z-P (declares Z-P) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A151 `D00061.t02` (dev, turn 2)

- **utterance**: Check Harbour Mast (also known as the mast) and put it second.
- **step**: ADD task inspect @ S-HARBOUR (declares S-HARBOUR) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A152 `D00061.t03` (dev, turn 3)

- **utterance**: Please watch Sector 21.
- **step**: ADD task monitor @ Z-21 (declares Z-21)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A153 `D00061.t04` (dev, turn 4)

- **utterance**: Make it priority 2.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A154 `D00061.t05` (dev, turn 5)

- **utterance**: Make the Sector 21 monitoring priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Sector 21 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A155 `D00061.t06` (dev, turn 6)

- **utterance**: Make the Zone P search the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone P search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A156 `D00029.t01` (test, turn 1)

- **utterance**: Patrol Lagoon Area and put it first.
- **step**: ADD task patrol @ Z-LAGOON (declares Z-LAGOON) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A157 `D00029.t02` (test, turn 2)

- **utterance**: Monitor Cable Mast and put it second.
- **step**: ADD task monitor @ S-CABLE (declares S-CABLE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A158 `D00029.t03` (test, turn 3)

- **utterance**: Sector 35: search.
- **step**: ADD task search @ Z-35 (declares Z-35)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A159 `D00029.t04` (test, turn 4)

- **utterance**: Actually, make it priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A160 `D00029.t05` (test, turn 5)

- **utterance**: Actually, make the Sector 35 search priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Sector 35 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A161 `D00029.t06` (test, turn 6)

- **utterance**: Actually, make the Lagoon Area patrol the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Lagoon Area patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A162 `D00013.t01` (train, turn 1)

- **utterance**: Watch Meadow Area and put it first.
- **step**: ADD task monitor @ Z-MEADOW (declares Z-MEADOW) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A163 `D00013.t02` (train, turn 2)

- **utterance**: Survey East Depot and put it second.
- **step**: ADD task survey @ S-EAST (declares S-EAST) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A164 `D00013.t03` (train, turn 3)

- **utterance**: Survey Zone I.
- **step**: ADD task survey @ Z-I (declares Z-I)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A165 `D00013.t04` (train, turn 4)

- **utterance**: Make that one priority 2 now.
- **step**: MODIFY T-3 level=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A166 `D00013.t05` (train, turn 5)

- **utterance**: Make the Zone I survey priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone I survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A167 `D00013.t06` (train, turn 6)

- **utterance**: Make the Meadow Area monitoring the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Meadow Area monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A168 `D00045.t01` (train, turn 1)

- **utterance**: Watch Zone J and put it first.
- **step**: ADD task monitor @ Z-J (declares Z-J) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A169 `D00045.t02` (train, turn 2)

- **utterance**: Watch Pump House and put it second.
- **step**: ADD task monitor @ S-PUMP-HOUSE (declares S-PUMP-HOUSE) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A170 `D00045.t03` (train, turn 3)

- **utterance**: Vineyard Area: scan.
- **step**: ADD task survey @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A171 `D00045.t04` (train, turn 4)

- **utterance**: Actually, make this one priority 2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A172 `D00045.t05` (train, turn 5)

- **utterance**: Actually, make the Vineyard Area survey priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Vineyard Area survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A173 `D00045.t06` (train, turn 6)

- **utterance**: Make the Zone J monitoring the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Zone J monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A174 `D00053.t01` (dev, turn 1)

- **utterance**: Scan Sector 26 and put it first.
- **step**: ADD task survey @ Z-26 (declares Z-26) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A175 `D00053.t02` (dev, turn 2)

- **utterance**: I want you to patrol Tram Depot.
- **step**: ADD task patrol @ S-TRAM (declares S-TRAM)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A176 `D00053.t03` (dev, turn 3)

- **utterance**: Search Sector 23 and put it first.
- **step**: ADD task search @ Z-23 (declares Z-23) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A177 `D00053.t04` (dev, turn 4)

- **utterance**: Make the Tram Depot patrol the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'the Tram Depot patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A178 `D00053.t05` (dev, turn 5)

- **utterance**: Actually, make it the secondary target.
- **step**: MODIFY T-2 rank=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A179 `D00053.t06` (dev, turn 6)

- **utterance**: Make the Sector 23 search the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Sector 23 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A180 `D00053.t07` (dev, turn 7)

- **utterance**: Make the Sector 26 survey priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Sector 26 survey')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A181 `D00021.t01` (test, turn 1)

- **utterance**: New task: patrol Sector 35, first.
- **step**: ADD task patrol @ Z-35 (declares Z-35) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A182 `D00021.t02` (test, turn 2)

- **utterance**: One more thing - check Bell Tower.
- **step**: ADD task inspect @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A183 `D00021.t03` (test, turn 3)

- **utterance**: New task: monitor Zone T, first.
- **step**: ADD task monitor @ Z-T (declares Z-T) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A184 `D00021.t04` (test, turn 4)

- **utterance**: Make the Bell Tower inspection the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Bell Tower inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A185 `D00021.t05` (test, turn 5)

- **utterance**: Make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A186 `D00021.t06` (test, turn 6)

- **utterance**: Make the Zone T monitoring the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Zone T monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A187 `D00021.t07` (test, turn 7)

- **utterance**: Actually, make the Sector 35 patrol priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Sector 35 patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A188 `D00005.t01` (train, turn 1)

- **utterance**: Scan Sector 3 and put it first.
- **step**: ADD task survey @ Z-3 (declares Z-3) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A189 `D00005.t02` (train, turn 2)

- **utterance**: I want you to monitor West Station.
- **step**: ADD task monitor @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A190 `D00005.t03` (train, turn 3)

- **utterance**: Check Marsh Area and put it first.
- **step**: ADD task inspect @ Z-MARSH (declares Z-MARSH) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A191 `D00005.t04` (train, turn 4)

- **utterance**: Make the West Station monitoring the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the West Station monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A192 `D00005.t05` (train, turn 5)

- **utterance**: Actually, make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A193 `D00005.t06` (train, turn 6)

- **utterance**: Make the Marsh Area inspection the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Marsh Area inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A194 `D00005.t07` (train, turn 7)

- **utterance**: Actually, make the Sector 3 survey priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Sector 3 survey')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A195 `D00037.t01` (train, turn 1)

- **utterance**: Patrol Sector 2 and put it first.
- **step**: ADD task patrol @ Z-2 (declares Z-2) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A196 `D00037.t02` (train, turn 2)

- **utterance**: Please patrol Stone Bridge.
- **step**: ADD task patrol @ S-STONE (declares S-STONE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A197 `D00037.t03` (train, turn 3)

- **utterance**: Survey Marsh Area and put it first.
- **step**: ADD task survey @ Z-MARSH (declares Z-MARSH) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A198 `D00037.t04` (train, turn 4)

- **utterance**: Make the Stone Bridge patrol the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Stone Bridge patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A199 `D00037.t05` (train, turn 5)

- **utterance**: Actually, make that second priority.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A200 `D00037.t06` (train, turn 6)

- **utterance**: Make the Marsh Area survey the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Marsh Area survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A201 `D00037.t07` (train, turn 7)

- **utterance**: Actually, make the Sector 2 patrol priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Sector 2 patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A202 `D00055.t01` (dev, turn 1)

- **utterance**: I want you to patrol Zone L (also known as sector lima).
- **step**: ADD task patrol @ Z-L (declares Z-L) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A203 `D00055.t02` (dev, turn 2)

- **utterance**: Assign UAV-7 with camera and thermal to the Zone L patrol.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A204 `D00055.t03` (dev, turn 3)

- **utterance**: Use UAV-8 (camera) for that one.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A205 `D00055.t04` (dev, turn 4)

- **utterance**: Also, inspect Ferry Terminal.
- **step**: ADD task inspect @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A206 `D00023.t01` (test, turn 1)

- **utterance**: Patrol Sector 33.
- **step**: ADD task patrol @ Z-33 (declares Z-33) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A207 `D00023.t02` (test, turn 2)

- **utterance**: Use UAV-11 (camera and thermal) for the Sector 33 patrol.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A208 `D00023.t03` (test, turn 3)

- **utterance**: Assign UAV-12 with camera to this one.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A209 `D00023.t04` (test, turn 4)

- **utterance**: I want you to search Bell Tower.
- **step**: ADD task search @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A210 `D00007.t01` (train, turn 1)

- **utterance**: Please watch Sector 3.
- **step**: ADD task monitor @ Z-3 (declares Z-3) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A211 `D00007.t02` (train, turn 2)

- **utterance**: Assign UAV-1 with camera and thermal to the Sector 3 monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A212 `D00007.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for it.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A213 `D00007.t04` (train, turn 4)

- **utterance**: Scan South Bridge.
- **step**: ADD task survey @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A214 `D00039.t01` (train, turn 1)

- **utterance**: I want you to patrol Vineyard Area.
- **step**: ADD task patrol @ Z-VINEYARD (declares Z-VINEYARD) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A215 `D00039.t02` (train, turn 2)

- **utterance**: Assign UAV-1 with camera and thermal to the Vineyard Area patrol.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A216 `D00039.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for it.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A217 `D00039.t04` (train, turn 4)

- **utterance**: I want you to survey Clock Tower.
- **step**: ADD task survey @ S-CLOCK (declares S-CLOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A218 `D00056.t01` (dev, turn 1)

- **utterance**: Also, patrol Zone K (also known as sector kilo).
- **step**: ADD task patrol @ Z-K (declares Z-K)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A219 `D00056.t02` (dev, turn 2)

- **utterance**: Add a new zone called Moor Field.
- **step**: DECLARE entity Z-MOOR (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A220 `D00056.t03` (dev, turn 3)

- **utterance**: Zone K is inside Moor Field.
- **step**: ADD relation Z-K inside Z-MOOR
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A221 `D00056.t04` (dev, turn 4)

- **utterance**: Do not enter Moor Field.
- **step**: ADD constraint avoid_zone @ Z-MOOR
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A222 `D00056.t05` (dev, turn 5)

- **utterance**: Please scan Ridge Station.
- **step**: ADD task survey @ S-RIDGE (declares S-RIDGE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A223 `D00024.t01` (test, turn 1)

- **utterance**: Please look for Prairie Field.
- **step**: ADD task search @ Z-PRAIRIE (declares Z-PRAIRIE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A224 `D00024.t02` (test, turn 2)

- **utterance**: Add a new zone called Glacier Sector.
- **step**: DECLARE entity Z-GLACIER (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A225 `D00024.t03` (test, turn 3)

- **utterance**: Prairie Field is within Glacier Sector.
- **step**: ADD relation Z-PRAIRIE inside Z-GLACIER
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A226 `D00024.t04` (test, turn 4)

- **utterance**: Stay out of Glacier Sector.
- **step**: ADD constraint avoid_zone @ Z-GLACIER
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A227 `D00024.t05` (test, turn 5)

- **utterance**: Also, map Customs House.
- **step**: ADD task survey @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A228 `D00008.t01` (train, turn 1)

- **utterance**: I want you to patrol Zone C.
- **step**: ADD task patrol @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A229 `D00008.t02` (train, turn 2)

- **utterance**: Add a new zone called Zone I.
- **step**: DECLARE entity Z-I (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A230 `D00008.t03` (train, turn 3)

- **utterance**: Zone C is inside Zone I.
- **step**: ADD relation Z-C inside Z-I
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A231 `D00008.t04` (train, turn 4)

- **utterance**: Avoid Zone I.
- **step**: ADD constraint avoid_zone @ Z-I
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A232 `D00008.t05` (train, turn 5)

- **utterance**: Also, monitor East Depot.
- **step**: ADD task monitor @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A233 `D00040.t01` (train, turn 1)

- **utterance**: Watch Basin Field.
- **step**: ADD task monitor @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A234 `D00040.t02` (train, turn 2)

- **utterance**: There is a new zone called Zone D.
- **step**: DECLARE entity Z-D (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A235 `D00040.t03` (train, turn 3)

- **utterance**: Basin Field is inside Zone D.
- **step**: ADD relation Z-BASIN inside Z-D
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A236 `D00040.t04` (train, turn 4)

- **utterance**: Important: avoid Zone D.
- **step**: ADD constraint avoid_zone @ Z-D
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A237 `D00040.t05` (train, turn 5)

- **utterance**: Please patrol Brick Hangar.
- **step**: ADD task patrol @ S-BRICK (declares S-BRICK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A238 `D00062.t01` (dev, turn 1)

- **utterance**: Also, patrol Sector 22.
- **step**: ADD task patrol @ Z-22 (declares Z-22)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A239 `D00062.t02` (dev, turn 2)

- **utterance**: Please scan Sector 27.
- **step**: ADD task survey @ Z-27 (declares Z-27)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A240 `D00062.t03` (dev, turn 3)

- **utterance**: Sector 22 is north of Sector 27.
- **step**: ADD relation Z-22 north_of Z-27
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A241 `D00062.t04` (dev, turn 4)

- **utterance**: Sector 22 is south of Sector 27.
- **step**: ADD relation Z-22 south_of Z-27
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A242 `D00062.t05` (dev, turn 5)

- **utterance**: Cancel the Sector 22 patrol.
- **step**: REMOVE T-1 (ref 'the Sector 22 patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A243 `D00030.t01` (test, turn 1)

- **utterance**: I want you to watch Sector 37.
- **step**: ADD task monitor @ Z-37 (declares Z-37)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A244 `D00030.t02` (test, turn 2)

- **utterance**: Also, search Sector 33.
- **step**: ADD task search @ Z-33 (declares Z-33)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A245 `D00030.t03` (test, turn 3)

- **utterance**: Sector 37 is north of Sector 33.
- **step**: ADD relation Z-37 north_of Z-33
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A246 `D00030.t04` (test, turn 4)

- **utterance**: Sector 37 is south of Sector 33.
- **step**: ADD relation Z-37 south_of Z-33
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A247 `D00030.t05` (test, turn 5)

- **utterance**: Forget it, drop the Sector 37 monitoring.
- **step**: REMOVE T-1 (ref 'the Sector 37 monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A248 `D00014.t01` (train, turn 1)

- **utterance**: Quarry Field: search.
- **step**: ADD task search @ Z-QUARRY (declares Z-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A249 `D00014.t02` (train, turn 2)

- **utterance**: Zone F: survey.
- **step**: ADD task survey @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A250 `D00014.t03` (train, turn 3)

- **utterance**: Quarry Field is north of Zone F.
- **step**: ADD relation Z-QUARRY north_of Z-F
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A251 `D00014.t04` (train, turn 4)

- **utterance**: Quarry Field is south of Zone F.
- **step**: ADD relation Z-QUARRY south_of Z-F
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A252 `D00014.t05` (train, turn 5)

- **utterance**: Cancel the Quarry Field search.
- **step**: REMOVE T-1 (ref 'the Quarry Field search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A253 `D00046.t01` (train, turn 1)

- **utterance**: Please inspect Sector 4.
- **step**: ADD task inspect @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A254 `D00046.t02` (train, turn 2)

- **utterance**: Zone D: survey.
- **step**: ADD task survey @ Z-D (declares Z-D)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A255 `D00046.t03` (train, turn 3)

- **utterance**: Sector 4 is north of Zone D.
- **step**: ADD relation Z-4 north_of Z-D
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A256 `D00046.t04` (train, turn 4)

- **utterance**: Sector 4 is south of Zone D.
- **step**: ADD relation Z-4 south_of Z-D
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A257 `D00046.t05` (train, turn 5)

- **utterance**: Forget it, drop the Sector 4 inspection.
- **step**: REMOVE T-1 (ref 'the Sector 4 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A258 `D00063.t01` (dev, turn 1)

- **utterance**: I want you to survey Zone O.
- **step**: ADD task survey @ Z-O (declares Z-O)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A259 `D00063.t02` (dev, turn 2)

- **utterance**: Also, scan Gully Area.
- **step**: ADD task survey @ Z-GULLY (declares Z-GULLY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A260 `D00063.t03` (dev, turn 3)

- **utterance**: Please scan Zone O.
- **step**: ADD task survey @ Z-O
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A261 `D00063.t04` (dev, turn 4)

- **utterance**: On second thought, move the Gully Area survey to Zone O.
- **step**: MODIFY T-2 target -> Z-O (ref 'the Gully Area survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A262 `D00063.t05` (dev, turn 5)

- **utterance**: I want you to survey Zone O as backup.
- **step**: ADD task survey @ Z-O role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A263 `D00063.t06` (dev, turn 6)

- **utterance**: Cancel the Gully Area survey.
- **step**: REMOVE T-2 (ref 'the Gully Area survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A264 `D00031.t01` (test, turn 1)

- **utterance**: Next up, Sector 38 needs a monitoring.
- **step**: ADD task monitor @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A265 `D00031.t02` (test, turn 2)

- **utterance**: One more thing - watch Lagoon Area.
- **step**: ADD task monitor @ Z-LAGOON (declares Z-LAGOON)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A266 `D00031.t03` (test, turn 3)

- **utterance**: Go ahead and monitor Sector 38.
- **step**: ADD task monitor @ Z-38
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A267 `D00031.t04` (test, turn 4)

- **utterance**: Change of plan: move the Lagoon Area monitoring over to Sector 38.
- **step**: MODIFY T-2 target -> Z-38 (ref 'the Lagoon Area monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A268 `D00031.t05` (test, turn 5)

- **utterance**: Sector 38, monitor it as backup.
- **step**: ADD task monitor @ Z-38 role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A269 `D00031.t06` (test, turn 6)

- **utterance**: Let us drop the Lagoon Area monitoring then.
- **step**: REMOVE T-2 (ref 'the Lagoon Area monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A270 `D00015.t01` (train, turn 1)

- **utterance**: Please patrol Plaza Sector.
- **step**: ADD task patrol @ Z-PLAZA (declares Z-PLAZA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A271 `D00015.t02` (train, turn 2)

- **utterance**: Patrol Zone E.
- **step**: ADD task patrol @ Z-E (declares Z-E)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A272 `D00015.t03` (train, turn 3)

- **utterance**: Please patrol Plaza Sector.
- **step**: ADD task patrol @ Z-PLAZA
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A273 `D00015.t04` (train, turn 4)

- **utterance**: On second thought, move the Zone E patrol to Plaza Sector.
- **step**: MODIFY T-2 target -> Z-PLAZA (ref 'the Zone E patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A274 `D00015.t05` (train, turn 5)

- **utterance**: Also, patrol Plaza Sector as backup.
- **step**: ADD task patrol @ Z-PLAZA role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A275 `D00015.t06` (train, turn 6)

- **utterance**: Forget it, drop the Zone E patrol.
- **step**: REMOVE T-2 (ref 'the Zone E patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A276 `D00047.t01` (train, turn 1)

- **utterance**: Meadow Area: inspect.
- **step**: ADD task inspect @ Z-MEADOW (declares Z-MEADOW)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A277 `D00047.t02` (train, turn 2)

- **utterance**: Also, check Zone C.
- **step**: ADD task inspect @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A278 `D00047.t03` (train, turn 3)

- **utterance**: Inspect Meadow Area.
- **step**: ADD task inspect @ Z-MEADOW
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A279 `D00047.t04` (train, turn 4)

- **utterance**: Move the Zone C inspection to Meadow Area.
- **step**: MODIFY T-2 target -> Z-MEADOW (ref 'the Zone C inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A280 `D00047.t05` (train, turn 5)

- **utterance**: Also, inspect Meadow Area as backup.
- **step**: ADD task inspect @ Z-MEADOW role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A281 `D00047.t06` (train, turn 6)

- **utterance**: Cancel the Zone C inspection.
- **step**: REMOVE T-2 (ref 'the Zone C inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A282 `D00052.t01` (dev, turn 1)

- **utterance**: Also, monitor Sector 24 at 10:00 for 20 minutes.
- **step**: ADD task monitor @ Z-24 (declares Z-24) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A283 `D00052.t02` (dev, turn 2)

- **utterance**: I want you to patrol Canal Lock.
- **step**: ADD task patrol @ S-CANAL-LOCK (declares S-CANAL-LOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A284 `D00052.t03` (dev, turn 3)

- **utterance**: Do the Sector 24 monitoring for 5 minutes.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 300}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A285 `D00052.t04` (dev, turn 4)

- **utterance**: Do that for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A286 `D00020.t01` (test, turn 1)

- **utterance**: One more thing - keep an eye on Lagoon Area at 10:00 for 20 minutes.
- **step**: ADD task monitor @ Z-LAGOON (declares Z-LAGOON) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A287 `D00020.t02` (test, turn 2)

- **utterance**: One more thing - map Old Quarry (also known as the pit).
- **step**: ADD task survey @ S-OLD-QUARRY (declares S-OLD-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A288 `D00020.t03` (test, turn 3)

- **utterance**: Schedule the Lagoon Area monitoring by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A289 `D00020.t04` (test, turn 4)

- **utterance**: This one runs for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A290 `D00004.t01` (train, turn 1)

- **utterance**: Search Vineyard Area for 10 minutes.
- **step**: ADD task search @ Z-VINEYARD (declares Z-VINEYARD) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A291 `D00004.t02` (train, turn 2)

- **utterance**: Old Mill: search.
- **step**: ADD task search @ S-OLD-MILL (declares S-OLD-MILL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A292 `D00004.t03` (train, turn 3)

- **utterance**: Keep the Vineyard Area search by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A293 `D00004.t04` (train, turn 4)

- **utterance**: Keep this one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A294 `D00036.t01` (train, turn 1)

- **utterance**: Search Sector 2 for 10 minutes.
- **step**: ADD task search @ Z-2 (declares Z-2) window={'duration_s': 600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A295 `D00036.t02` (train, turn 2)

- **utterance**: I want you to patrol West Station.
- **step**: ADD task patrol @ S-WEST (declares S-WEST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A296 `D00036.t03` (train, turn 3)

- **utterance**: Do the Sector 2 search by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A297 `D00036.t04` (train, turn 4)

- **utterance**: Do that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A298 `D00060.t01` (dev, turn 1)

- **utterance**: Please patrol Zone N from 12:00 to 13:00.
- **step**: ADD task patrol @ Z-N (declares Z-N) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A299 `D00060.t02` (dev, turn 2)

- **utterance**: Scan River Bridge from 09:00 to 09:30.
- **step**: ADD task survey @ S-RIVER (declares S-RIVER) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A300 `D00060.t03` (dev, turn 3)

- **utterance**: Do the River Bridge survey only after the Zone N patrol.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A301 `D00060.t04` (dev, turn 4)

- **utterance**: Heads up: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A302 `D00060.t05` (dev, turn 5)

- **utterance**: Sector 28: patrol.
- **step**: ADD task patrol @ Z-28 (declares Z-28)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A303 `D00060.t06` (dev, turn 6)

- **utterance**: Keep it at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A304 `D00028.t01` (test, turn 1)

- **utterance**: Glacier Sector, search it from 12:00 to 13:00.
- **step**: ADD task search @ Z-GLACIER (declares Z-GLACIER) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A305 `D00028.t02` (test, turn 2)

- **utterance**: Next up, Cable Mast needs a patrol from 09:00 to 09:30.
- **step**: ADD task patrol @ S-CABLE (declares S-CABLE) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A306 `D00028.t03` (test, turn 3)

- **utterance**: Hold the Cable Mast patrol until after the Glacier Sector search is done.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A307 `D00028.t04` (test, turn 4)

- **utterance**: Be advised: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A308 `D00028.t05` (test, turn 5)

- **utterance**: Sector 38, search it.
- **step**: ADD task search @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A309 `D00028.t06` (test, turn 6)

- **utterance**: Limit this one to at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A310 `D00012.t01` (train, turn 1)

- **utterance**: Marsh Area: patrol from 12:00 to 13:00.
- **step**: ADD task patrol @ Z-MARSH (declares Z-MARSH) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A311 `D00012.t02` (train, turn 2)

- **utterance**: Please patrol Water Plant from 09:00 to 09:30.
- **step**: ADD task patrol @ S-WATER-PLANT (declares S-WATER-PLANT) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A312 `D00012.t03` (train, turn 3)

- **utterance**: Do the Water Plant patrol only after the Marsh Area patrol.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A313 `D00012.t04` (train, turn 4)

- **utterance**: No flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A314 `D00012.t05` (train, turn 5)

- **utterance**: Please check Sector 3.
- **step**: ADD task inspect @ Z-3 (declares Z-3)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A315 `D00012.t06` (train, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A316 `D00044.t01` (train, turn 1)

- **utterance**: Search Meadow Area from 12:00 to 13:00.
- **step**: ADD task search @ Z-MEADOW (declares Z-MEADOW) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A317 `D00044.t02` (train, turn 2)

- **utterance**: Please patrol Clock Tower from 09:00 to 09:30.
- **step**: ADD task patrol @ S-CLOCK (declares S-CLOCK) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A318 `D00044.t03` (train, turn 3)

- **utterance**: Do the Clock Tower patrol only after the Meadow Area search.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A319 `D00044.t04` (train, turn 4)

- **utterance**: No flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A320 `D00044.t05` (train, turn 5)

- **utterance**: Please patrol Paddock Area.
- **step**: ADD task patrol @ Z-PADDOCK (declares Z-PADDOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A321 `D00044.t06` (train, turn 6)

- **utterance**: Keep that one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A322 `D00059.t01` (dev, turn 1)

- **utterance**: Follow the tanker along Route Violet.
- **step**: ADD task track @ R-VIOLET (declares R-VIOLET) params={'subject': 'the tanker'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A323 `D00059.t02` (dev, turn 2)

- **utterance**: Deliver the medical kit to Waypoint Oscar.
- **step**: ADD task deliver @ W-OSCAR (declares W-OSCAR) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A324 `D00059.t03` (dev, turn 3)

- **utterance**: Make it the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A325 `D00059.t04` (dev, turn 4)

- **utterance**: Return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A326 `D00059.t05` (dev, turn 5)

- **utterance**: Make the Route Violet tracking second priority now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Violet tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A327 `D00059.t06` (dev, turn 6)

- **utterance**: Cancel the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A328 `D00027.t01` (test, turn 1)

- **utterance**: Tail the cargo ship on Route Scarlet.
- **step**: ADD task track @ R-SCARLET (declares R-SCARLET) params={'subject': 'the cargo ship'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A329 `D00027.t02` (test, turn 2)

- **utterance**: Take the medical kit to Waypoint Tango and bring it.
- **step**: ADD task deliver @ W-TANGO (declares W-TANGO) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A330 `D00027.t03` (test, turn 3)

- **utterance**: Mark this one the main target.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A331 `D00027.t04` (test, turn 4)

- **utterance**: Afterwards, come back to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A332 `D00027.t05` (test, turn 5)

- **utterance**: Actually, set the Route Scarlet tracking the next priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Scarlet tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A333 `D00027.t06` (test, turn 6)

- **utterance**: Let us scrap the Home Pad return then.
- **step**: REMOVE T-3 (ref 'the Home Pad return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A334 `D00011.t01` (train, turn 1)

- **utterance**: Track the convoy along Route Red (also known as the red corridor).
- **step**: ADD task track @ R-RED (declares R-RED) params={'subject': 'the convoy'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A335 `D00011.t02` (train, turn 2)

- **utterance**: Deliver the medical kit to Waypoint Four.
- **step**: ADD task deliver @ W-FOUR (declares W-FOUR) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A336 `D00011.t03` (train, turn 3)

- **utterance**: Make that one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A337 `D00011.t04` (train, turn 4)

- **utterance**: Return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A338 `D00011.t05` (train, turn 5)

- **utterance**: Make the Route Red tracking the secondary target now.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Red tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A339 `D00011.t06` (train, turn 6)

- **utterance**: Drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A340 `D00043.t01` (train, turn 1)

- **utterance**: Keep on the white van: track it along Birch Path.
- **step**: ADD task track @ R-BIRCH (declares R-BIRCH) params={'subject': 'the white van'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A341 `D00043.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint Three: deliver it there.
- **step**: ADD task deliver @ W-THREE (declares W-THREE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A342 `D00043.t03` (train, turn 3)

- **utterance**: Actually, make this one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A343 `D00043.t04` (train, turn 4)

- **utterance**: Return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A344 `D00043.t05` (train, turn 5)

- **utterance**: Make the Birch Path tracking the secondary target now.
- **step**: MODIFY T-1 rank=2 (ref 'the Birch Path tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A345 `D00043.t06` (train, turn 6)

- **utterance**: Forget it, drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A346 `D00057.t01` (dev, turn 1)

- **utterance**: Please watch Sector 24.
- **step**: ADD task monitor @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A347 `D00057.t02` (dev, turn 2)

- **utterance**: Refuel at Sector 24.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A348 `D00057.t03` (dev, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A349 `D00057.t04` (dev, turn 4)

- **utterance**: I want you to patrol Chapel Tower.
- **step**: ADD task patrol @ S-CHAPEL (declares S-CHAPEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A350 `D00057.t05` (dev, turn 5)

- **utterance**: Refuel at Chapel Tower.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A351 `D00057.t06` (dev, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A352 `D00025.t01` (test, turn 1)

- **utterance**: Also, look for Sector 37.
- **step**: ADD task search @ Z-37 (declares Z-37)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A353 `D00025.t02` (test, turn 2)

- **utterance**: Call the police to Sector 37.
- **step**: UNSUPPORTED action 'call the police to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A354 `D00025.t03` (test, turn 3)

- **utterance**: Copy, carry on.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A355 `D00025.t04` (test, turn 4)

- **utterance**: I want you to map Old Quarry (also known as the pit).
- **step**: ADD task survey @ S-OLD-QUARRY (declares S-OLD-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A356 `D00025.t05` (test, turn 5)

- **utterance**: Evacuate Old Quarry.
- **step**: UNSUPPORTED action 'evacuate'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A357 `D00025.t06` (test, turn 6)

- **utterance**: Roger, no change.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A358 `D00009.t01` (train, turn 1)

- **utterance**: Please check Sector 6.
- **step**: ADD task inspect @ Z-6 (declares Z-6)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A359 `D00009.t02` (train, turn 2)

- **utterance**: Land on Sector 6.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A360 `D00009.t03` (train, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A361 `D00009.t04` (train, turn 4)

- **utterance**: Please survey South Bridge.
- **step**: ADD task survey @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A362 `D00009.t05` (train, turn 5)

- **utterance**: Land on South Bridge.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A363 `D00009.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A364 `D00041.t01` (train, turn 1)

- **utterance**: Zone E: patrol.
- **step**: ADD task patrol @ Z-E (declares Z-E)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A365 `D00041.t02` (train, turn 2)

- **utterance**: Land on Zone E.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A366 `D00041.t03` (train, turn 3)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A367 `D00041.t04` (train, turn 4)

- **utterance**: Also, patrol Old Mill.
- **step**: ADD task patrol @ S-OLD-MILL (declares S-OLD-MILL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A368 `D00041.t05` (train, turn 5)

- **utterance**: Refuel at Old Mill.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A369 `D00041.t06` (train, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

## Self-consistency repeats (answer blind; do not look up part A)

### R001 `D00062.t05` (dev, turn 5)

- **utterance**: Cancel the Sector 22 patrol.
- **step**: REMOVE T-1 (ref 'the Sector 22 patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R002 `D00045.t03` (train, turn 3)

- **utterance**: Vineyard Area: scan.
- **step**: ADD task survey @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R003 `D00043.t04` (train, turn 4)

- **utterance**: Return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R004 `D00009.t05` (train, turn 5)

- **utterance**: Land on South Bridge.
- **step**: UNSUPPORTED action 'land on'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R005 `D00024.t05` (test, turn 5)

- **utterance**: Also, map Customs House.
- **step**: ADD task survey @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R006 `D00021.t02` (test, turn 2)

- **utterance**: One more thing - check Bell Tower.
- **step**: ADD task inspect @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R007 `D00041.t06` (train, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R008 `D00013.t06` (train, turn 6)

- **utterance**: Make the Meadow Area monitoring the lowest priority now.
- **step**: MODIFY T-1 rank=last (ref 'the Meadow Area monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R009 `D00010.t08` (train, turn 8)

- **utterance**: Also, fly to Zone G.
- **step**: ADD task traverse @ Z-G
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R010 `D00013.t01` (train, turn 1)

- **utterance**: Watch Meadow Area and put it first.
- **step**: ADD task monitor @ Z-MEADOW (declares Z-MEADOW) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R011 `D00016.t05` (test, turn 5)

- **utterance**: Forget it, drop the Hilltop Hangar patrol.
- **step**: REMOVE T-2 (ref 'the Hilltop Hangar patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R012 `D00030.t03` (test, turn 3)

- **utterance**: Sector 37 is north of Sector 33.
- **step**: ADD relation Z-37 north_of Z-33
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R013 `D00026.t09` (test, turn 9)

- **utterance**: Waive that restriction; proceed to Zone X for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-X window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R014 `D00055.t04` (dev, turn 4)

- **utterance**: Also, inspect Ferry Terminal.
- **step**: ADD task inspect @ S-FERRY-TERMINAL (declares S-FERRY-TERMINAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R015 `D00028.t06` (test, turn 6)

- **utterance**: Limit this one to at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R016 `D00045.t04` (train, turn 4)

- **utterance**: Actually, make this one priority 2.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R017 `D00048.t04` (dev, turn 4)

- **utterance**: Move the Sector 24 search to Zone K (also known as sector kilo).
- **step**: MODIFY T-1 target -> Z-K (ref 'the Sector 24 search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R018 `D00057.t06` (dev, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R019 `D00031.t04` (test, turn 4)

- **utterance**: Change of plan: move the Lagoon Area monitoring over to Sector 38.
- **step**: MODIFY T-2 target -> Z-38 (ref 'the Lagoon Area monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R020 `D00051.t01` (dev, turn 1)

- **utterance**: Search Zone N and patrol Sector 28.
- **step**: ADD task search @ Z-N (declares Z-N) ; ADD task patrol @ Z-28 (declares Z-28)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R021 `D00047.t06` (train, turn 6)

- **utterance**: Cancel the Zone C inspection.
- **step**: REMOVE T-2 (ref 'the Zone C inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R022 `D00032.t05` (train, turn 5)

- **utterance**: Forget it, drop the Timber Warehouse search.
- **step**: REMOVE T-2 (ref 'the Timber Warehouse search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R023 `D00019.t01` (test, turn 1)

- **utterance**: Inspect Crater Sector and patrol Sector 35.
- **step**: ADD task inspect @ Z-CRATER (declares Z-CRATER) ; ADD task patrol @ Z-35 (declares Z-35)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=['hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R024 `D00052.t02` (dev, turn 2)

- **utterance**: I want you to patrol Canal Lock.
- **step**: ADD task patrol @ S-CANAL-LOCK (declares S-CANAL-LOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R025 `D00012.t05` (train, turn 5)

- **utterance**: Please check Sector 3.
- **step**: ADD task inspect @ Z-3 (declares Z-3)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R026 `D00029.t04` (test, turn 4)

- **utterance**: Actually, make it priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R027 `D00046.t01` (train, turn 1)

- **utterance**: Please inspect Sector 4.
- **step**: ADD task inspect @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R028 `D00058.t02` (dev, turn 2)

- **utterance**: I want you to scan Weir Station.
- **step**: ADD task survey @ S-WEIR (declares S-WEIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R029 `D00050.t04` (dev, turn 4)

- **utterance**: Override that restriction and fly to Lakeshore Field for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-LAKESHORE window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R030 `D00044.t06` (train, turn 6)

- **utterance**: Keep that one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R031 `D00001.t03` (train, turn 3)

- **utterance**: Search Zone G as backup.
- **step**: ADD task search @ Z-G (declares Z-G) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R032 `D00041.t01` (train, turn 1)

- **utterance**: Zone E: patrol.
- **step**: ADD task patrol @ Z-E (declares Z-E)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R033 `D00020.t02` (test, turn 2)

- **utterance**: One more thing - map Old Quarry (also known as the pit).
- **step**: ADD task survey @ S-OLD-QUARRY (declares S-OLD-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R034 `D00027.t01` (test, turn 1)

- **utterance**: Tail the cargo ship on Route Scarlet.
- **step**: ADD task track @ R-SCARLET (declares R-SCARLET) params={'subject': 'the cargo ship'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R035 `D00012.t04` (train, turn 4)

- **utterance**: No flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R036 `D00024.t01` (test, turn 1)

- **utterance**: Please look for Prairie Field.
- **step**: ADD task search @ Z-PRAIRIE (declares Z-PRAIRIE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R037 `D00050.t03` (dev, turn 3)

- **utterance**: Fly to Lakeshore Field for 30 seconds.
- **step**: ADD task traverse @ Z-LAKESHORE window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

