# Human audit sheet

- seed: 0; per (family, split) cell: 20; items: 372; self-consistency repeats: 38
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
- constraint_conflict_override / test: 4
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

- **utterance**: Inspect Zone L (also known as sector lima) and patrol Heath Area.
- **step**: ADD task inspect @ Z-L (declares Z-L) ; ADD task patrol @ Z-HEATH (declares Z-HEATH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A002 `D00051.t02` (dev, turn 2)

- **utterance**: Move that one to Bluff Sector.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A003 `D00051.t03` (dev, turn 3)

- **utterance**: Zone L.
- **step**: ANSWER 'Zone L' -> MODIFY T-1 target -> Z-BLUFF (ref 'that one')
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

- **utterance**: Survey Lighthouse Tower, then inspect Ore Warehouse.
- **step**: ADD task survey @ S-LIGHTHOUSE (declares S-LIGHTHOUSE) ; ADD task inspect @ S-ORE (declares S-ORE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A006 `D00051.t06` (dev, turn 6)

- **utterance**: Move that one to Reservoir Field.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A007 `D00051.t07` (dev, turn 7)

- **utterance**: I mean the last one.
- **step**: ANSWER 'the last one' -> MODIFY T-4 target -> Z-RESERVOIR (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A008 `D00019.t01` (test, turn 1)

- **utterance**: Survey Zone U and patrol Delta Field.
- **step**: ADD task survey @ Z-U (declares Z-U) ; ADD task patrol @ Z-DELTA (declares Z-DELTA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=['hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A009 `D00019.t02` (test, turn 2)

- **utterance**: Move that one to Crater Sector.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=['hard_coreference_ambiguity']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A010 `D00019.t03` (test, turn 3)

- **utterance**: The Zone U survey.
- **step**: ANSWER 'the Zone U survey' -> MODIFY T-1 target -> Z-CRATER (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A011 `D00019.t04` (test, turn 4)

- **utterance**: Actually, make the other one the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A012 `D00019.t05` (test, turn 5)

- **utterance**: Search Cable Mast and inspect Cliff Station.
- **step**: ADD task search @ S-CABLE (declares S-CABLE) ; ADD task inspect @ S-CLIFF (declares S-CLIFF)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=['hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A013 `D00019.t06` (test, turn 6)

- **utterance**: Move that one to Sector 34.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=['hard_coreference_ambiguity']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A014 `D00019.t07` (test, turn 7)

- **utterance**: The last one.
- **step**: ANSWER 'the last one' -> MODIFY T-4 target -> Z-34 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=['hard_clarification_continuation']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A015 `D00003.t01` (train, turn 1)

- **utterance**: Check Zone H and patrol Zone A (also known as sector alpha).
- **step**: ADD task inspect @ Z-H (declares Z-H) ; ADD task patrol @ Z-A (declares Z-A)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A016 `D00003.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Sector 4.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A017 `D00003.t03` (train, turn 3)

- **utterance**: I mean T-1.
- **step**: ANSWER 'T-1' -> MODIFY T-1 target -> Z-4 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A018 `D00003.t04` (train, turn 4)

- **utterance**: Make the other one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A019 `D00003.t05` (train, turn 5)

- **utterance**: Scan Brick Hangar and inspect South Bridge.
- **step**: ADD task survey @ S-BRICK (declares S-BRICK) ; ADD task inspect @ S-SOUTH (declares S-SOUTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A020 `D00003.t06` (train, turn 6)

- **utterance**: On second thought, move that one to Sector 5.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A021 `D00003.t07` (train, turn 7)

- **utterance**: I mean Brick Hangar.
- **step**: ANSWER 'Brick Hangar' -> MODIFY T-3 target -> Z-5 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A022 `D00035.t01` (train, turn 1)

- **utterance**: Search Paddock Area and patrol Zone F.
- **step**: ADD task search @ Z-PADDOCK (declares Z-PADDOCK) ; ADD task patrol @ Z-F (declares Z-F)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A023 `D00035.t02` (train, turn 2)

- **utterance**: On second thought, move that one to Quarry Field.
- **step**: AMBIGUOUS ref 'that one' among ('T-1', 'T-2') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 1->1
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A024 `D00035.t03` (train, turn 3)

- **utterance**: T-2.
- **step**: ANSWER 'T-2' -> MODIFY T-2 target -> Z-QUARRY (ref 'that one')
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

- **utterance**: Search North Tower (also known as the tower) and inspect Water Plant.
- **step**: ADD task search @ S-NORTH (declares S-NORTH) ; ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A027 `D00035.t06` (train, turn 6)

- **utterance**: Move that one to Basin Field.
- **step**: AMBIGUOUS ref 'that one' among ('T-3', 'T-4') -> NEEDS_CLARIFICATION
- **gold**: op=MODIFY ops=['MODIFY'] resolution=NEEDS_CLARIFICATION conflicts=['reference_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['ambiguity', 'clarify', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A028 `D00035.t07` (train, turn 7)

- **utterance**: I mean the first one.
- **step**: ANSWER 'the first one' -> MODIFY T-3 target -> Z-BASIN (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['clarify', 'clarification_continuation', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A029 `D00048.t01` (dev, turn 1)

- **utterance**: Also, search Terrace Sector.
- **step**: ADD task search @ Z-TERRACE (declares Z-TERRACE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A030 `D00048.t02` (dev, turn 2)

- **utterance**: Also, monitor River Bridge.
- **step**: ADD task monitor @ S-RIVER (declares S-RIVER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A031 `D00048.t03` (dev, turn 3)

- **utterance**: Make that the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A032 `D00048.t04` (dev, turn 4)

- **utterance**: Move the Terrace Sector search to Sector 25.
- **step**: MODIFY T-1 target -> Z-25 (ref 'the Terrace Sector search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A033 `D00048.t05` (dev, turn 5)

- **utterance**: Drop the River Bridge monitoring.
- **step**: REMOVE T-2 (ref 'the River Bridge monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A034 `D00016.t01` (test, turn 1)

- **utterance**: Also, search Zone U.
- **step**: ADD task search @ Z-U (declares Z-U)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A035 `D00016.t02` (test, turn 2)

- **utterance**: Also, patrol Cable Mast.
- **step**: ADD task patrol @ S-CABLE (declares S-CABLE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A036 `D00016.t03` (test, turn 3)

- **utterance**: Make that the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A037 `D00016.t04` (test, turn 4)

- **utterance**: On second thought, move the Zone U search to Zone Y.
- **step**: MODIFY T-1 target -> Z-Y (ref 'the Zone U search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A038 `D00016.t05` (test, turn 5)

- **utterance**: Forget it, drop the Cable Mast patrol.
- **step**: REMOVE T-2 (ref 'the Cable Mast patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A039 `D00000.t01` (train, turn 1)

- **utterance**: Please search Zone D.
- **step**: ADD task search @ Z-D (declares Z-D)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A040 `D00000.t02` (train, turn 2)

- **utterance**: Stone Bridge: survey.
- **step**: ADD task survey @ S-STONE (declares S-STONE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A041 `D00000.t03` (train, turn 3)

- **utterance**: Make it the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A042 `D00000.t04` (train, turn 4)

- **utterance**: On second thought, move the Zone D search to Sector 5.
- **step**: MODIFY T-1 target -> Z-5 (ref 'the Zone D search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A043 `D00000.t05` (train, turn 5)

- **utterance**: Forget it, drop the Stone Bridge survey.
- **step**: REMOVE T-2 (ref 'the Stone Bridge survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A044 `D00032.t01` (train, turn 1)

- **utterance**: Please search Zone C.
- **step**: ADD task search @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A045 `D00032.t02` (train, turn 2)

- **utterance**: Timber Warehouse: scan.
- **step**: ADD task survey @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A046 `D00032.t03` (train, turn 3)

- **utterance**: Make this one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A047 `D00032.t04` (train, turn 4)

- **utterance**: Move the Zone C search to Zone J.
- **step**: MODIFY T-1 target -> Z-J (ref 'the Zone C search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A048 `D00032.t05` (train, turn 5)

- **utterance**: Forget it, drop the Timber Warehouse survey.
- **step**: REMOVE T-2 (ref 'the Timber Warehouse survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A049 `D00050.t01` (dev, turn 1)

- **utterance**: Sector 24: search.
- **step**: ADD task search @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A050 `D00050.t02` (dev, turn 2)

- **utterance**: Do not enter Moor Field.
- **step**: ADD constraint avoid_zone @ Z-MOOR
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A051 `D00050.t03` (dev, turn 3)

- **utterance**: Fly to Moor Field for 30 seconds.
- **step**: ADD task traverse @ Z-MOOR window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A052 `D00050.t04` (dev, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A053 `D00050.t05` (dev, turn 5)

- **utterance**: Moor Field: enter.
- **step**: ADD task traverse @ Z-MOOR
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A054 `D00018.t01` (test, turn 1)

- **utterance**: Next up, Summit Field needs a inspection.
- **step**: ADD task inspect @ Z-SUMMIT (declares Z-SUMMIT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A055 `D00018.t02` (test, turn 2)

- **utterance**: Rule for today: do not enter Zone U.
- **step**: ADD constraint avoid_zone @ Z-U
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A056 `D00018.t03` (test, turn 3)

- **utterance**: Go ahead and enter Zone U for 30 seconds.
- **step**: ADD task traverse @ Z-U window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A057 `D00018.t04` (test, turn 4)

- **utterance**: I am overriding that restriction: fly to Zone U for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-U window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A058 `D00002.t01` (train, turn 1)

- **utterance**: Also, monitor Zone B (also known as sector bravo).
- **step**: ADD task monitor @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A059 `D00002.t02` (train, turn 2)

- **utterance**: Important: do not enter Sector 3.
- **step**: ADD constraint avoid_zone @ Z-3
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A060 `D00002.t03` (train, turn 3)

- **utterance**: Fly to Sector 3 for 30 seconds.
- **step**: ADD task traverse @ Z-3 window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A061 `D00002.t04` (train, turn 4)

- **utterance**: Override that restriction and fly to Sector 3 for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-3 window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A062 `D00034.t01` (train, turn 1)

- **utterance**: Search Zone A (also known as sector alpha).
- **step**: ADD task search @ Z-A (declares Z-A)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A063 `D00034.t02` (train, turn 2)

- **utterance**: Important: avoid Vineyard Area.
- **step**: ADD constraint avoid_zone @ Z-VINEYARD
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A064 `D00034.t03` (train, turn 3)

- **utterance**: Please fly to Vineyard Area for 30 seconds.
- **step**: ADD task traverse @ Z-VINEYARD window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A065 `D00034.t04` (train, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A066 `D00034.t05` (train, turn 5)

- **utterance**: Fly to Vineyard Area.
- **step**: ADD task traverse @ Z-VINEYARD
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A067 `D00049.t01` (dev, turn 1)

- **utterance**: Register Ferry Terminal as a structure.
- **step**: DECLARE entity S-FERRY-TERMINAL (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A068 `D00049.t02` (dev, turn 2)

- **utterance**: Ferry Terminal: patrol.
- **step**: ADD task patrol @ S-FERRY-TERMINAL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A069 `D00049.t03` (dev, turn 3)

- **utterance**: Please survey Sector 28 as backup.
- **step**: ADD task survey @ Z-28 (declares Z-28) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A070 `D00049.t04` (dev, turn 4)

- **utterance**: Also, enter Route Amber (also known as the amber corridor).
- **step**: ADD task traverse @ R-AMBER (declares R-AMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A071 `D00049.t05` (dev, turn 5)

- **utterance**: Make the amber corridor the top priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the amber corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A072 `D00017.t01` (test, turn 1)

- **utterance**: Define Bell Tower as a new structure.
- **step**: DECLARE entity S-BELL (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A073 `D00017.t02` (test, turn 2)

- **utterance**: Next up, Bell Tower needs a survey.
- **step**: ADD task survey @ S-BELL
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A074 `D00017.t03` (test, turn 3)

- **utterance**: Go ahead and scan Summit Field as backup.
- **step**: ADD task survey @ Z-SUMMIT (declares Z-SUMMIT) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A075 `D00017.t04` (test, turn 4)

- **utterance**: Go ahead and fly to Route Ivory (also known as the ivory corridor).
- **step**: ADD task traverse @ R-IVORY (declares R-IVORY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A076 `D00017.t05` (test, turn 5)

- **utterance**: Actually, make the ivory corridor the highest priority.
- **step**: MODIFY T-3 rank=1 (ref 'the ivory corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A077 `D00001.t01` (train, turn 1)

- **utterance**: Create a new structure named South Bridge.
- **step**: DECLARE entity S-SOUTH (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A078 `D00001.t02` (train, turn 2)

- **utterance**: Also, inspect South Bridge.
- **step**: ADD task inspect @ S-SOUTH
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A079 `D00001.t03` (train, turn 3)

- **utterance**: Search Basin Field as backup.
- **step**: ADD task search @ Z-BASIN (declares Z-BASIN) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A080 `D00001.t04` (train, turn 4)

- **utterance**: Please enter Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A081 `D00001.t05` (train, turn 5)

- **utterance**: Make the red corridor the top priority now.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A082 `D00033.t01` (train, turn 1)

- **utterance**: Log a new structure: Grain Silo.
- **step**: DECLARE entity S-GRAIN-SILO (structure)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A083 `D00033.t02` (train, turn 2)

- **utterance**: Please search Grain Silo.
- **step**: ADD task search @ S-GRAIN-SILO
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A084 `D00033.t03` (train, turn 3)

- **utterance**: I want you to monitor Paddock Area as a backup.
- **step**: ADD task monitor @ Z-PADDOCK (declares Z-PADDOCK) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A085 `D00033.t04` (train, turn 4)

- **utterance**: Please fly to Route Red (also known as the red corridor).
- **step**: ADD task traverse @ R-RED (declares R-RED)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A086 `D00033.t05` (train, turn 5)

- **utterance**: Make the red corridor the highest priority.
- **step**: MODIFY T-3 rank=1 (ref 'the red corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A087 `D00054.t01` (dev, turn 1)

- **utterance**: Also, survey Sector 24.
- **step**: ADD task survey @ Z-24 (declares Z-24)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A088 `D00054.t02` (dev, turn 2)

- **utterance**: Quarry Depot: check.
- **step**: ADD task inspect @ S-QUARRY (declares S-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A089 `D00054.t03` (dev, turn 3)

- **utterance**: Start the Quarry Depot inspection after the Sector 24 survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A090 `D00054.t04` (dev, turn 4)

- **utterance**: Do the Sector 24 survey only after the Quarry Depot inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A091 `D00054.t05` (dev, turn 5)

- **utterance**: Forget it, cancel the Sector 24 survey.
- **step**: REMOVE T-1 (ref 'the Sector 24 survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A092 `D00022.t01` (test, turn 1)

- **utterance**: Sector 33, patrol it.
- **step**: ADD task patrol @ Z-33 (declares Z-33)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A093 `D00022.t02` (test, turn 2)

- **utterance**: Next up, Bell Tower needs a inspection.
- **step**: ADD task inspect @ S-BELL (declares S-BELL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A094 `D00022.t03` (test, turn 3)

- **utterance**: Sequence: the Sector 33 patrol, then the Bell Tower inspection after it.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A095 `D00022.t04` (test, turn 4)

- **utterance**: Hold the Sector 33 patrol until after the Bell Tower inspection is done.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A096 `D00022.t05` (test, turn 5)

- **utterance**: Let us drop the Sector 33 patrol then.
- **step**: REMOVE T-1 (ref 'the Sector 33 patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A097 `D00006.t01` (train, turn 1)

- **utterance**: I want you to survey Vineyard Area.
- **step**: ADD task survey @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A098 `D00006.t02` (train, turn 2)

- **utterance**: Stone Bridge: check.
- **step**: ADD task inspect @ S-STONE (declares S-STONE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A099 `D00006.t03` (train, turn 3)

- **utterance**: Start the Stone Bridge inspection after the Vineyard Area survey.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A100 `D00006.t04` (train, turn 4)

- **utterance**: Do the Vineyard Area survey only after the Stone Bridge inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A101 `D00006.t05` (train, turn 5)

- **utterance**: Cancel the Vineyard Area survey.
- **step**: REMOVE T-1 (ref 'the Vineyard Area survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A102 `D00038.t01` (train, turn 1)

- **utterance**: I want you to monitor Sector 3.
- **step**: ADD task monitor @ Z-3 (declares Z-3)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A103 `D00038.t02` (train, turn 2)

- **utterance**: I want you to check Signal Mast.
- **step**: ADD task inspect @ S-SIGNAL (declares S-SIGNAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A104 `D00038.t03` (train, turn 3)

- **utterance**: Start the Signal Mast inspection after the Sector 3 monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['dependency'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A105 `D00038.t04` (train, turn 4)

- **utterance**: Do the Sector 3 monitoring only after the Signal Mast inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A106 `D00038.t05` (train, turn 5)

- **utterance**: Drop the Sector 3 monitoring.
- **step**: REMOVE T-1 (ref 'the Sector 3 monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['remove', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A107 `D00058.t01` (dev, turn 1)

- **utterance**: Watch Terrace Sector; treat it as the top priority.
- **step**: ADD task monitor @ Z-TERRACE (declares Z-TERRACE) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A108 `D00058.t02` (dev, turn 2)

- **utterance**: River Bridge: inspect.
- **step**: ADD task inspect @ S-RIVER (declares S-RIVER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A109 `D00058.t03` (dev, turn 3)

- **utterance**: Make this one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A110 `D00058.t04` (dev, turn 4)

- **utterance**: Important: avoid Sector 27.
- **step**: ADD constraint avoid_zone @ Z-27
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A111 `D00058.t05` (dev, turn 5)

- **utterance**: Enter Route Indigo as backup.
- **step**: ADD task traverse @ R-INDIGO (declares R-INDIGO) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A112 `D00058.t06` (dev, turn 6)

- **utterance**: On second thought, move the River Bridge inspection to Sector 23.
- **step**: MODIFY T-2 target -> Z-23 (ref 'the River Bridge inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A113 `D00058.t07` (dev, turn 7)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A114 `D00058.t08` (dev, turn 8)

- **utterance**: Fly to Sector 27.
- **step**: ADD task traverse @ Z-27
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A115 `D00058.t09` (dev, turn 9)

- **utterance**: Override that restriction and enter Sector 27 for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-27 window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A116 `D00058.t10` (dev, turn 10)

- **utterance**: Forget it, cancel the Terrace Sector monitoring.
- **step**: REMOVE T-1 (ref 'the Terrace Sector monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A117 `D00058.t11` (dev, turn 11)

- **utterance**: Make the other one the lowest priority now.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A118 `D00058.t12` (dev, turn 12)

- **utterance**: Please hover Waypoint Kilo.
- **step**: ADD task hold @ W-KILO (declares W-KILO)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A119 `D00058.t13` (dev, turn 13)

- **utterance**: Make that one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A120 `D00026.t01` (test, turn 1)

- **utterance**: Number one: look for Glacier Sector.
- **step**: ADD task search @ Z-GLACIER (declares Z-GLACIER) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_lexical'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A121 `D00026.t02` (test, turn 2)

- **utterance**: Cable Mast: examine.
- **step**: ADD task inspect @ S-CABLE (declares S-CABLE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A122 `D00026.t03` (test, turn 3)

- **utterance**: Set that one the main target now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A123 `D00026.t04` (test, turn 4)

- **utterance**: Stay out of Zone T.
- **step**: ADD constraint avoid_zone @ Z-T
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A124 `D00026.t05` (test, turn 5)

- **utterance**: Please proceed to Route Scarlet as reserve.
- **step**: ADD task traverse @ R-SCARLET (declares R-SCARLET) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A125 `D00026.t06` (test, turn 6)

- **utterance**: Redirect the Cable Mast inspection to Sector 36.
- **step**: MODIFY T-2 target -> Z-36 (ref 'the Cable Mast inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A126 `D00026.t07` (test, turn 7)

- **utterance**: Copy, carry on.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A127 `D00026.t08` (test, turn 8)

- **utterance**: Please head to Zone T.
- **step**: ADD task traverse @ Z-T
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A128 `D00026.t09` (test, turn 9)

- **utterance**: Waive that restriction; head to Zone T for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-T window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A129 `D00026.t10` (test, turn 10)

- **utterance**: Scrap the Glacier Sector search.
- **step**: REMOVE T-1 (ref 'the Glacier Sector search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A130 `D00026.t11` (test, turn 11)

- **utterance**: Set the other one the last priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_priority', 'hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A131 `D00026.t12` (test, turn 12)

- **utterance**: Loiter Waypoint Uniform.
- **step**: ADD task hold @ W-UNIFORM (declares W-UNIFORM)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A132 `D00026.t13` (test, turn 13)

- **utterance**: Actually, set it the last priority.
- **step**: MODIFY T-5 rank=last (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue', 'ood_lexical'] hard_sets=['hard_priority', 'hard_long_context', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A133 `D00010.t02` (train, turn 2)

- **utterance**: Also, check East Depot.
- **step**: ADD task inspect @ S-EAST (declares S-EAST)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A134 `D00010.t03` (train, turn 3)

- **utterance**: Make that one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A135 `D00010.t04` (train, turn 4)

- **utterance**: Important: do not enter Zone J.
- **step**: ADD constraint avoid_zone @ Z-J
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A136 `D00010.t05` (train, turn 5)

- **utterance**: I want you to enter Cedar Lane as a backup.
- **step**: ADD task traverse @ R-CEDAR (declares R-CEDAR) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A137 `D00010.t08` (train, turn 8)

- **utterance**: I want you to fly to Zone J.
- **step**: ADD task traverse @ Z-J
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A138 `D00010.t09` (train, turn 9)

- **utterance**: Override that restriction; enter Zone J for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-J window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A139 `D00010.t10` (train, turn 10)

- **utterance**: Forget it, cancel the Zone D monitoring.
- **step**: REMOVE T-1 (ref 'the Zone D monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A140 `D00010.t11` (train, turn 11)

- **utterance**: Actually, make the other one the lowest priority.
- **step**: MODIFY T-4 rank=last (ref 'the other one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 8->9
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A141 `D00010.t12` (train, turn 12)

- **utterance**: Hover Waypoint One.
- **step**: ADD task hold @ W-ONE (declares W-ONE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A142 `D00010.t13` (train, turn 13)

- **utterance**: Actually, make this one the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A143 `D00042.t01` (train, turn 1)

- **utterance**: Make Sector 2 the top priority - check it.
- **step**: ADD task inspect @ Z-2 (declares Z-2) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A144 `D00042.t03` (train, turn 3)

- **utterance**: Make it the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A145 `D00042.t04` (train, turn 4)

- **utterance**: Important: avoid Quarry Field.
- **step**: ADD constraint avoid_zone @ Z-QUARRY
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A146 `D00042.t05` (train, turn 5)

- **utterance**: Please fly to Route Green as a backup.
- **step**: ADD task traverse @ R-GREEN (declares R-GREEN) role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A147 `D00042.t07` (train, turn 7)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A148 `D00042.t08` (train, turn 8)

- **utterance**: Fly to Quarry Field.
- **step**: ADD task traverse @ Z-QUARRY
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 6->6
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A149 `D00042.t09` (train, turn 9)

- **utterance**: Override that restriction; fly to Quarry Field for 30 seconds.
- **step**: OVERRIDE C-1 (ref 'that restriction') + ADD task traverse @ Z-QUARRY window={'duration_s': 30}
- **gold**: op=OVERRIDE ops=['OVERRIDE', 'ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 6->7
- **labels**: categories=['override', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A150 `D00042.t10` (train, turn 10)

- **utterance**: Drop the Sector 2 inspection.
- **step**: REMOVE T-1 (ref 'the Sector 2 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 7->8
- **labels**: categories=['remove', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A151 `D00042.t12` (train, turn 12)

- **utterance**: Waypoint Seven: hover.
- **step**: ADD task hold @ W-SEVEN (declares W-SEVEN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 9->10
- **labels**: categories=['simple_add', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A152 `D00042.t13` (train, turn 13)

- **utterance**: Make that the lowest priority.
- **step**: MODIFY T-5 rank=last (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 10->11
- **labels**: categories=['modify', 'priority_update', 'coreference', 'long_dialogue'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A153 `D00061.t01` (dev, turn 1)

- **utterance**: The highest priority: inspect Heath Area.
- **step**: ADD task inspect @ Z-HEATH (declares Z-HEATH) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A154 `D00061.t02` (dev, turn 2)

- **utterance**: Put the Quarry Depot monitoring second.
- **step**: ADD task monitor @ S-QUARRY (declares S-QUARRY) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A155 `D00061.t03` (dev, turn 3)

- **utterance**: Check Zone N.
- **step**: ADD task inspect @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A156 `D00061.t04` (dev, turn 4)

- **utterance**: Make that priority 2 now.
- **step**: MODIFY T-3 level=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A157 `D00061.t05` (dev, turn 5)

- **utterance**: Actually, make the Zone N inspection priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Zone N inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A158 `D00061.t06` (dev, turn 6)

- **utterance**: Make the Heath Area inspection the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Heath Area inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A159 `D00029.t01` (test, turn 1)

- **utterance**: The highest priority: search Zone S (also known as sector sierra).
- **step**: ADD task search @ Z-S (declares Z-S) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A160 `D00029.t02` (test, turn 2)

- **utterance**: Put the Airship Hangar patrol second.
- **step**: ADD task patrol @ S-AIRSHIP (declares S-AIRSHIP) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A161 `D00029.t03` (test, turn 3)

- **utterance**: Please inspect Crater Sector.
- **step**: ADD task inspect @ Z-CRATER (declares Z-CRATER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A162 `D00029.t04` (test, turn 4)

- **utterance**: Make this one priority 2 now.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A163 `D00029.t05` (test, turn 5)

- **utterance**: Actually, make the Crater Sector inspection priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Crater Sector inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A164 `D00029.t06` (test, turn 6)

- **utterance**: Actually, make the Zone S search the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone S search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A165 `D00013.t01` (train, turn 1)

- **utterance**: Survey Paddock Area and make it the top priority.
- **step**: ADD task survey @ Z-PADDOCK (declares Z-PADDOCK) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A166 `D00013.t02` (train, turn 2)

- **utterance**: Watch North Tower (also known as the tower) and make it the secondary target.
- **step**: ADD task monitor @ S-NORTH (declares S-NORTH) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A167 `D00013.t03` (train, turn 3)

- **utterance**: Inspect Sector 4.
- **step**: ADD task inspect @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A168 `D00013.t04` (train, turn 4)

- **utterance**: Make that priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A169 `D00013.t05` (train, turn 5)

- **utterance**: Make the Sector 4 inspection priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Sector 4 inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A170 `D00013.t06` (train, turn 6)

- **utterance**: Actually, make the Paddock Area survey the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Paddock Area survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A171 `D00045.t01` (train, turn 1)

- **utterance**: Inspect Zone H and make it the top priority.
- **step**: ADD task inspect @ Z-H (declares Z-H) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A172 `D00045.t02` (train, turn 2)

- **utterance**: Put the South Bridge monitoring second.
- **step**: ADD task monitor @ S-SOUTH (declares S-SOUTH) rank=2
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A173 `D00045.t03` (train, turn 3)

- **utterance**: Also, patrol Sector 6.
- **step**: ADD task patrol @ Z-6 (declares Z-6)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A174 `D00045.t04` (train, turn 4)

- **utterance**: Make that one priority level 2.
- **step**: MODIFY T-3 level=2 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A175 `D00045.t05` (train, turn 5)

- **utterance**: Make the Sector 6 patrol priority 3.
- **step**: MODIFY T-3 level=3 (ref 'the Sector 6 patrol')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A176 `D00045.t06` (train, turn 6)

- **utterance**: Make the Zone H inspection the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Zone H inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A177 `D00053.t01` (dev, turn 1)

- **utterance**: Patrol Reservoir Field and make it the top priority.
- **step**: ADD task patrol @ Z-RESERVOIR (declares Z-RESERVOIR) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A178 `D00053.t02` (dev, turn 2)

- **utterance**: Please scan Coastal Hangar.
- **step**: ADD task survey @ S-COASTAL (declares S-COASTAL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A179 `D00053.t03` (dev, turn 3)

- **utterance**: Make Sector 22 the top priority - watch it.
- **step**: ADD task monitor @ Z-22 (declares Z-22) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A180 `D00053.t04` (dev, turn 4)

- **utterance**: Make the Coastal Hangar survey the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Coastal Hangar survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A181 `D00053.t05` (dev, turn 5)

- **utterance**: Actually, make it the secondary target.
- **step**: MODIFY T-2 rank=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A182 `D00053.t06` (dev, turn 6)

- **utterance**: Make the Sector 22 monitoring the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Sector 22 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A183 `D00053.t07` (dev, turn 7)

- **utterance**: Make the Reservoir Field patrol priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Reservoir Field patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A184 `D00021.t01` (test, turn 1)

- **utterance**: Search Summit Field; that one is the top priority.
- **step**: ADD task search @ Z-SUMMIT (declares Z-SUMMIT) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A185 `D00021.t02` (test, turn 2)

- **utterance**: One more thing - monitor Observatory Dome.
- **step**: ADD task monitor @ S-OBSERVATORY-DOME (declares S-OBSERVATORY-DOME)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A186 `D00021.t03` (test, turn 3)

- **utterance**: Sector 37 goes first - check it.
- **step**: ADD task inspect @ Z-37 (declares Z-37) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound', 'ood_pattern'] hard_sets=['hard_priority', 'hard_compound', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A187 `D00021.t04` (test, turn 4)

- **utterance**: Make the Observatory Dome monitoring the top priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Observatory Dome monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A188 `D00021.t05` (test, turn 5)

- **utterance**: Make that the secondary target now.
- **step**: MODIFY T-2 rank=2 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A189 `D00021.t06` (test, turn 6)

- **utterance**: Make the Sector 37 inspection the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Sector 37 inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A190 `D00021.t07` (test, turn 7)

- **utterance**: Make the Summit Field search priority 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Summit Field search')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A191 `D00005.t01` (train, turn 1)

- **utterance**: The highest priority: patrol Zone E.
- **step**: ADD task patrol @ Z-E (declares Z-E) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A192 `D00005.t02` (train, turn 2)

- **utterance**: I want you to scan Timber Warehouse.
- **step**: ADD task survey @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A193 `D00005.t03` (train, turn 3)

- **utterance**: Watch Sector 4 and put it first.
- **step**: ADD task monitor @ Z-4 (declares Z-4) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A194 `D00005.t04` (train, turn 4)

- **utterance**: Make the Timber Warehouse survey the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'the Timber Warehouse survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A195 `D00005.t05` (train, turn 5)

- **utterance**: Make it the secondary target.
- **step**: MODIFY T-2 rank=2 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A196 `D00005.t06` (train, turn 6)

- **utterance**: Make the Sector 4 monitoring the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Sector 4 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A197 `D00005.t07` (train, turn 7)

- **utterance**: Make the Zone E patrol priority 2 now.
- **step**: MODIFY T-1 level=2 (ref 'the Zone E patrol')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A198 `D00037.t01` (train, turn 1)

- **utterance**: Inspect Sector 3 and make it the top priority.
- **step**: ADD task inspect @ Z-3 (declares Z-3) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A199 `D00037.t02` (train, turn 2)

- **utterance**: Please monitor Fuel Depot.
- **step**: ADD task monitor @ S-FUEL (declares S-FUEL)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A200 `D00037.t03` (train, turn 3)

- **utterance**: Monitor Sector 2 and make it the highest priority.
- **step**: ADD task monitor @ Z-2 (declares Z-2) rank=1
- **gold**: op=ADD ops=['ADD', 'MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A201 `D00037.t04` (train, turn 4)

- **utterance**: Make the Fuel Depot monitoring the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'the Fuel Depot monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A202 `D00037.t05` (train, turn 5)

- **utterance**: Make this one second priority now.
- **step**: MODIFY T-2 rank=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A203 `D00037.t06` (train, turn 6)

- **utterance**: Make the Sector 2 monitoring the lowest priority.
- **step**: MODIFY T-3 rank=last (ref 'the Sector 2 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A204 `D00037.t07` (train, turn 7)

- **utterance**: Actually, make the Sector 3 inspection priority level 2.
- **step**: MODIFY T-1 level=2 (ref 'the Sector 3 inspection')
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 6->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A205 `D00055.t01` (dev, turn 1)

- **utterance**: Please patrol Sector 22.
- **step**: ADD task patrol @ Z-22 (declares Z-22) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A206 `D00055.t02` (dev, turn 2)

- **utterance**: Use UAV-7 (camera and thermal) for the Sector 22 patrol.
- **step**: ADD resource U-UAV-7 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A207 `D00055.t03` (dev, turn 3)

- **utterance**: Assign UAV-8 with camera to it.
- **step**: ADD resource U-UAV-8 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A208 `D00055.t04` (dev, turn 4)

- **utterance**: Also, search Harbour Mast (also known as the mast).
- **step**: ADD task search @ S-HARBOUR (declares S-HARBOUR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A209 `D00023.t01` (test, turn 1)

- **utterance**: Inspect Sector 35.
- **step**: ADD task inspect @ Z-35 (declares Z-35) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A210 `D00023.t02` (test, turn 2)

- **utterance**: Use UAV-11 (camera and thermal) for the Sector 35 inspection.
- **step**: ADD resource U-UAV-11 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A211 `D00023.t03` (test, turn 3)

- **utterance**: Assign UAV-12 with camera to that one.
- **step**: ADD resource U-UAV-12 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A212 `D00023.t04` (test, turn 4)

- **utterance**: Monitor Reactor Building.
- **step**: ADD task monitor @ S-REACTOR (declares S-REACTOR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A213 `D00007.t01` (train, turn 1)

- **utterance**: I want you to scan Sector 3.
- **step**: ADD task survey @ Z-3 (declares Z-3) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A214 `D00007.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Sector 3 survey.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A215 `D00007.t03` (train, turn 3)

- **utterance**: Use UAV-2 (camera) for it.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A216 `D00007.t04` (train, turn 4)

- **utterance**: Inspect Water Plant.
- **step**: ADD task inspect @ S-WATER-PLANT (declares S-WATER-PLANT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A217 `D00039.t01` (train, turn 1)

- **utterance**: I want you to watch Basin Field.
- **step**: ADD task monitor @ Z-BASIN (declares Z-BASIN) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A218 `D00039.t02` (train, turn 2)

- **utterance**: Use UAV-1 (camera and thermal) for the Basin Field monitoring.
- **step**: ADD resource U-UAV-1 ('camera', 'thermal') -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['resource'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A219 `D00039.t03` (train, turn 3)

- **utterance**: Assign UAV-2 with camera to this one.
- **step**: ADD resource U-UAV-2 ('camera',) -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['resource_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['resource', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A220 `D00039.t04` (train, turn 4)

- **utterance**: Scan Wind Turbine.
- **step**: ADD task survey @ S-WIND-TURBINE (declares S-WIND-TURBINE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A221 `D00056.t01` (dev, turn 1)

- **utterance**: Zone N: monitor.
- **step**: ADD task monitor @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A222 `D00056.t02` (dev, turn 2)

- **utterance**: Log a new zone: Zone K (also known as sector kilo).
- **step**: DECLARE entity Z-K (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A223 `D00056.t03` (dev, turn 3)

- **utterance**: Zone N is inside Zone K.
- **step**: ADD relation Z-N inside Z-K
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A224 `D00056.t04` (dev, turn 4)

- **utterance**: Important: do not enter Zone K.
- **step**: ADD constraint avoid_zone @ Z-K
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A225 `D00056.t05` (dev, turn 5)

- **utterance**: Patrol River Bridge.
- **step**: ADD task patrol @ S-RIVER (declares S-RIVER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A226 `D00024.t01` (test, turn 1)

- **utterance**: Keep an eye on Summit Field.
- **step**: ADD task monitor @ Z-SUMMIT (declares Z-SUMMIT)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A227 `D00024.t02` (test, turn 2)

- **utterance**: Introduce Dune Area as a new zone.
- **step**: DECLARE entity Z-DUNE (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A228 `D00024.t03` (test, turn 3)

- **utterance**: Summit Field is within Dune Area.
- **step**: ADD relation Z-SUMMIT inside Z-DUNE
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A229 `D00024.t04` (test, turn 4)

- **utterance**: Stay out of Dune Area.
- **step**: ADD constraint avoid_zone @ Z-DUNE
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_contradiction', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A230 `D00024.t05` (test, turn 5)

- **utterance**: Sweep Mine Depot.
- **step**: ADD task survey @ S-MINE (declares S-MINE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A231 `D00008.t01` (train, turn 1)

- **utterance**: I want you to monitor Orchard Field.
- **step**: ADD task monitor @ Z-ORCHARD (declares Z-ORCHARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A232 `D00008.t02` (train, turn 2)

- **utterance**: There is a new zone called Zone C.
- **step**: DECLARE entity Z-C (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A233 `D00008.t03` (train, turn 3)

- **utterance**: Orchard Field is inside Zone C.
- **step**: ADD relation Z-ORCHARD inside Z-C
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A234 `D00008.t04` (train, turn 4)

- **utterance**: Avoid Zone C.
- **step**: ADD constraint avoid_zone @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A235 `D00008.t05` (train, turn 5)

- **utterance**: I want you to search Rail Yard.
- **step**: ADD task search @ S-RAIL-YARD (declares S-RAIL-YARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A236 `D00040.t01` (train, turn 1)

- **utterance**: Quarry Field: scan.
- **step**: ADD task survey @ Z-QUARRY (declares Z-QUARRY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A237 `D00040.t02` (train, turn 2)

- **utterance**: Add a new zone called Basin Field.
- **step**: DECLARE entity Z-BASIN (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A238 `D00040.t03` (train, turn 3)

- **utterance**: Quarry Field is inside Basin Field.
- **step**: ADD relation Z-QUARRY inside Z-BASIN
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A239 `D00040.t04` (train, turn 4)

- **utterance**: Important: do not enter Basin Field.
- **step**: ADD constraint avoid_zone @ Z-BASIN
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['conflicting_constraint', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A240 `D00040.t05` (train, turn 5)

- **utterance**: I want you to inspect Timber Warehouse.
- **step**: ADD task inspect @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A241 `D00062.t01` (dev, turn 1)

- **utterance**: Also, survey Hillside Area.
- **step**: ADD task survey @ Z-HILLSIDE (declares Z-HILLSIDE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A242 `D00062.t02` (dev, turn 2)

- **utterance**: Also, watch Sector 22.
- **step**: ADD task monitor @ Z-22 (declares Z-22)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A243 `D00062.t03` (dev, turn 3)

- **utterance**: Hillside Area is north of Sector 22.
- **step**: ADD relation Z-HILLSIDE north_of Z-22
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A244 `D00062.t04` (dev, turn 4)

- **utterance**: Hillside Area is south of Sector 22.
- **step**: ADD relation Z-HILLSIDE south_of Z-22
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A245 `D00062.t05` (dev, turn 5)

- **utterance**: Forget it, cancel the Hillside Area survey.
- **step**: REMOVE T-1 (ref 'the Hillside Area survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A246 `D00030.t01` (test, turn 1)

- **utterance**: Scan Zone X.
- **step**: ADD task survey @ Z-X (declares Z-X)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A247 `D00030.t02` (test, turn 2)

- **utterance**: I want you to monitor Sector 38.
- **step**: ADD task monitor @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A248 `D00030.t03` (test, turn 3)

- **utterance**: Zone X is north of Sector 38.
- **step**: ADD relation Z-X north_of Z-38
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A249 `D00030.t04` (test, turn 4)

- **utterance**: Zone X is south of Sector 38.
- **step**: ADD relation Z-X south_of Z-38
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=['hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A250 `D00030.t05` (test, turn 5)

- **utterance**: Forget it, cancel the Zone X survey.
- **step**: REMOVE T-1 (ref 'the Zone X survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A251 `D00014.t01` (train, turn 1)

- **utterance**: I want you to inspect Basin Field.
- **step**: ADD task inspect @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A252 `D00014.t02` (train, turn 2)

- **utterance**: Paddock Area: inspect.
- **step**: ADD task inspect @ Z-PADDOCK (declares Z-PADDOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A253 `D00014.t03` (train, turn 3)

- **utterance**: Basin Field is north of Paddock Area.
- **step**: ADD relation Z-BASIN north_of Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A254 `D00014.t04` (train, turn 4)

- **utterance**: Basin Field is south of Paddock Area.
- **step**: ADD relation Z-BASIN south_of Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A255 `D00014.t05` (train, turn 5)

- **utterance**: Cancel the Basin Field inspection.
- **step**: REMOVE T-1 (ref 'the Basin Field inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A256 `D00046.t01` (train, turn 1)

- **utterance**: Search Paddock Area.
- **step**: ADD task search @ Z-PADDOCK (declares Z-PADDOCK)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A257 `D00046.t02` (train, turn 2)

- **utterance**: Please scan Sector 4.
- **step**: ADD task survey @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A258 `D00046.t03` (train, turn 3)

- **utterance**: Paddock Area is north of Sector 4.
- **step**: ADD relation Z-PADDOCK north_of Z-4
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A259 `D00046.t04` (train, turn 4)

- **utterance**: Paddock Area is south of Sector 4.
- **step**: ADD relation Z-PADDOCK south_of Z-4
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['spatial_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['spatial_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A260 `D00046.t05` (train, turn 5)

- **utterance**: Drop the Paddock Area search.
- **step**: REMOVE T-1 (ref 'the Paddock Area search')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A261 `D00063.t01` (dev, turn 1)

- **utterance**: Please watch Zone R.
- **step**: ADD task monitor @ Z-R (declares Z-R)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A262 `D00063.t02` (dev, turn 2)

- **utterance**: Please monitor Heath Area.
- **step**: ADD task monitor @ Z-HEATH (declares Z-HEATH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A263 `D00063.t03` (dev, turn 3)

- **utterance**: Please watch Zone R.
- **step**: ADD task monitor @ Z-R
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A264 `D00063.t04` (dev, turn 4)

- **utterance**: On second thought, move the Heath Area monitoring to Zone R.
- **step**: MODIFY T-2 target -> Z-R (ref 'the Heath Area monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A265 `D00063.t05` (dev, turn 5)

- **utterance**: Please watch Zone R as a backup.
- **step**: ADD task monitor @ Z-R role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A266 `D00063.t06` (dev, turn 6)

- **utterance**: Drop the Heath Area monitoring.
- **step**: REMOVE T-2 (ref 'the Heath Area monitoring')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A267 `D00031.t01` (test, turn 1)

- **utterance**: Next up, Relay Area needs a inspection.
- **step**: ADD task inspect @ Z-RELAY (declares Z-RELAY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A268 `D00031.t02` (test, turn 2)

- **utterance**: Next up, Sector 38 needs a inspection.
- **step**: ADD task inspect @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A269 `D00031.t03` (test, turn 3)

- **utterance**: Go ahead and inspect Relay Area.
- **step**: ADD task inspect @ Z-RELAY
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A270 `D00031.t04` (test, turn 4)

- **utterance**: Change of plan: move the Sector 38 inspection over to Relay Area.
- **step**: MODIFY T-2 target -> Z-RELAY (ref 'the Sector 38 inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference', 'ood_pattern'] hard_sets=['hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A271 `D00031.t05` (test, turn 5)

- **utterance**: Relay Area, check it as backup.
- **step**: ADD task inspect @ Z-RELAY role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A272 `D00031.t06` (test, turn 6)

- **utterance**: We no longer need the Sector 38 inspection; cancel it.
- **step**: REMOVE T-2 (ref 'the Sector 38 inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A273 `D00015.t01` (train, turn 1)

- **utterance**: I want you to check Zone B (also known as sector bravo).
- **step**: ADD task inspect @ Z-B (declares Z-B)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A274 `D00015.t02` (train, turn 2)

- **utterance**: Please inspect Basin Field.
- **step**: ADD task inspect @ Z-BASIN (declares Z-BASIN)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A275 `D00015.t03` (train, turn 3)

- **utterance**: Inspect Zone B.
- **step**: ADD task inspect @ Z-B
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A276 `D00015.t04` (train, turn 4)

- **utterance**: On second thought, move the Basin Field inspection to Zone B.
- **step**: MODIFY T-2 target -> Z-B (ref 'the Basin Field inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A277 `D00015.t05` (train, turn 5)

- **utterance**: Also, check Zone B as backup.
- **step**: ADD task inspect @ Z-B role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A278 `D00015.t06` (train, turn 6)

- **utterance**: Drop the Basin Field inspection.
- **step**: REMOVE T-2 (ref 'the Basin Field inspection')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A279 `D00047.t01` (train, turn 1)

- **utterance**: Please survey Zone C.
- **step**: ADD task survey @ Z-C (declares Z-C)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A280 `D00047.t02` (train, turn 2)

- **utterance**: Plaza Sector: scan.
- **step**: ADD task survey @ Z-PLAZA (declares Z-PLAZA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A281 `D00047.t03` (train, turn 3)

- **utterance**: Please survey Zone C.
- **step**: ADD task survey @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A282 `D00047.t04` (train, turn 4)

- **utterance**: Move the Plaza Sector survey to Zone C.
- **step**: MODIFY T-2 target -> Z-C (ref 'the Plaza Sector survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A283 `D00047.t05` (train, turn 5)

- **utterance**: Please survey Zone C as backup.
- **step**: ADD task survey @ Z-C role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A284 `D00047.t06` (train, turn 6)

- **utterance**: Drop the Plaza Sector survey.
- **step**: REMOVE T-2 (ref 'the Plaza Sector survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A285 `D00052.t01` (dev, turn 1)

- **utterance**: Zone Q: check from 09:00 to 09:30.
- **step**: ADD task inspect @ Z-Q (declares Z-Q) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A286 `D00052.t02` (dev, turn 2)

- **utterance**: Also, patrol Tram Depot.
- **step**: ADD task patrol @ S-TRAM (declares S-TRAM)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A287 `D00052.t03` (dev, turn 3)

- **utterance**: Keep the Zone Q inspection from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A288 `D00052.t04` (dev, turn 4)

- **utterance**: Keep that for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A289 `D00020.t01` (test, turn 1)

- **utterance**: Next up, Sector 32 (also known as the thirty-two) needs a inspection at 10:00 for 20 minutes.
- **step**: ADD task inspect @ Z-32 (declares Z-32) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A290 `D00020.t02` (test, turn 2)

- **utterance**: One more thing - circle Airship Hangar.
- **step**: ADD task patrol @ S-AIRSHIP (declares S-AIRSHIP)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A291 `D00020.t03` (test, turn 3)

- **utterance**: Schedule the Sector 32 inspection by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A292 `D00020.t04` (test, turn 4)

- **utterance**: Limit it to 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A293 `D00004.t01` (train, turn 1)

- **utterance**: Scan Zone G at 10:00 for 20 minutes.
- **step**: ADD task survey @ Z-G (declares Z-G) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A294 `D00004.t02` (train, turn 2)

- **utterance**: North Tower (also known as the tower): check.
- **step**: ADD task inspect @ S-NORTH (declares S-NORTH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A295 `D00004.t03` (train, turn 3)

- **utterance**: Do the Zone G survey by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A296 `D00004.t04` (train, turn 4)

- **utterance**: Keep that one for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A297 `D00036.t01` (train, turn 1)

- **utterance**: I want you to watch Vineyard Area from 09:00 to 09:30.
- **step**: ADD task monitor @ Z-VINEYARD (declares Z-VINEYARD) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A298 `D00036.t02` (train, turn 2)

- **utterance**: Also, check Pump House.
- **step**: ADD task inspect @ S-PUMP-HOUSE (declares S-PUMP-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A299 `D00036.t03` (train, turn 3)

- **utterance**: Keep the Vineyard Area monitoring by 11:00.
- **step**: MODIFY T-1 window replace TW-1 {'end_s': 39600}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A300 `D00036.t04` (train, turn 4)

- **utterance**: Do it for 30 seconds.
- **step**: MODIFY T-1 window replace TW-1 {'duration_s': 30}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'temporal_reference', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A301 `D00060.t01` (dev, turn 1)

- **utterance**: Search Sector 24 from 12:00 to 13:00.
- **step**: ADD task search @ Z-24 (declares Z-24) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A302 `D00060.t02` (dev, turn 2)

- **utterance**: Monitor Weir Station from 09:00 to 09:30.
- **step**: ADD task monitor @ S-WEIR (declares S-WEIR) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A303 `D00060.t03` (dev, turn 3)

- **utterance**: Start the Weir Station monitoring after the Sector 24 search.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A304 `D00060.t04` (dev, turn 4)

- **utterance**: No flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A305 `D00060.t05` (dev, turn 5)

- **utterance**: I want you to survey Zone N.
- **step**: ADD task survey @ Z-N (declares Z-N)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A306 `D00060.t06` (dev, turn 6)

- **utterance**: Keep this one at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A307 `D00028.t01` (test, turn 1)

- **utterance**: Next up, Crater Sector needs a monitoring from 12:00 to 13:00.
- **step**: ADD task monitor @ Z-CRATER (declares Z-CRATER) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A308 `D00028.t02` (test, turn 2)

- **utterance**: Next up, Customs House needs a inspection from 09:00 to 09:30.
- **step**: ADD task inspect @ S-CUSTOMS-HOUSE (declares S-CUSTOMS-HOUSE) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A309 `D00028.t03` (test, turn 3)

- **utterance**: The Customs House inspection comes after the Crater Sector monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A310 `D00028.t04` (test, turn 4)

- **utterance**: Be advised: no flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A311 `D00028.t05` (test, turn 5)

- **utterance**: One more thing - watch Sector 38.
- **step**: ADD task monitor @ Z-38 (declares Z-38)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A312 `D00028.t06` (test, turn 6)

- **utterance**: Limit this one to at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A313 `D00012.t01` (train, turn 1)

- **utterance**: Inspect Sector 6 from 12:00 to 13:00.
- **step**: ADD task inspect @ Z-6 (declares Z-6) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A314 `D00012.t02` (train, turn 2)

- **utterance**: Rail Yard: monitor from 09:00 to 09:30.
- **step**: ADD task monitor @ S-RAIL-YARD (declares S-RAIL-YARD) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A315 `D00012.t03` (train, turn 3)

- **utterance**: Start the Rail Yard monitoring after the Sector 6 inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A316 `D00012.t04` (train, turn 4)

- **utterance**: No flights at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A317 `D00012.t05` (train, turn 5)

- **utterance**: Monitor Sector 2.
- **step**: ADD task monitor @ Z-2 (declares Z-2)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A318 `D00012.t06` (train, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A319 `D00044.t01` (train, turn 1)

- **utterance**: I want you to inspect Zone I from 12:00 to 13:00.
- **step**: ADD task inspect @ Z-I (declares Z-I) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A320 `D00044.t02` (train, turn 2)

- **utterance**: Search Pump House from 09:00 to 09:30.
- **step**: ADD task search @ S-PUMP-HOUSE (declares S-PUMP-HOUSE) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A321 `D00044.t03` (train, turn 3)

- **utterance**: Start the Pump House search after the Zone I inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A322 `D00044.t04` (train, turn 4)

- **utterance**: Heads up: no flying at 10:00 for 20 minutes.
- **step**: ADD constraint no_fly_window @ (global) window={'start_s': 36000, 'duration_s': 1200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add', 'constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A323 `D00044.t05` (train, turn 5)

- **utterance**: Also, scan Zone G.
- **step**: ADD task survey @ Z-G (declares Z-G)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A324 `D00044.t06` (train, turn 6)

- **utterance**: Keep that at 10:00 for 5 minutes.
- **step**: MODIFY T-3 window attach {'start_s': 36000, 'duration_s': 300}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 4->4
- **labels**: categories=['temporal_reference', 'conflicting_constraint', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A325 `D00059.t01` (dev, turn 1)

- **utterance**: Keep on the tanker: track it along Route Silver.
- **step**: ADD task track @ R-SILVER (declares R-SILVER) params={'subject': 'the tanker'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A326 `D00059.t02` (dev, turn 2)

- **utterance**: Deliver the medical kit to Waypoint Mike.
- **step**: ADD task deliver @ W-MIKE (declares W-MIKE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A327 `D00059.t03` (dev, turn 3)

- **utterance**: Actually, make that one the top priority.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A328 `D00059.t04` (dev, turn 4)

- **utterance**: Return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A329 `D00059.t05` (dev, turn 5)

- **utterance**: Make the Route Silver tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Silver tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A330 `D00059.t06` (dev, turn 6)

- **utterance**: Forget it, drop the Forward Base return.
- **step**: REMOVE T-3 (ref 'the Forward Base return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A331 `D00027.t01` (test, turn 1)

- **utterance**: Tail the bus on Maple Lane.
- **step**: ADD task track @ R-MAPLE (declares R-MAPLE) params={'subject': 'the bus'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A332 `D00027.t02` (test, turn 2)

- **utterance**: Bring the medical kit at Waypoint Uniform.
- **step**: ADD task deliver @ W-UNIFORM (declares W-UNIFORM) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A333 `D00027.t03` (test, turn 3)

- **utterance**: Mark it the main target now.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A334 `D00027.t04` (test, turn 4)

- **utterance**: Afterwards, come back to Home Pad by 11:00.
- **step**: ADD task return_to_base @ S-HOME-PAD (declares S-HOME-PAD) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A335 `D00027.t05` (test, turn 5)

- **utterance**: Set the Maple Lane tracking the next priority.
- **step**: MODIFY T-1 rank=2 (ref 'the Maple Lane tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'ood_lexical'] hard_sets=['hard_priority', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A336 `D00027.t06` (test, turn 6)

- **utterance**: Please scrap the Home Pad return entirely.
- **step**: REMOVE T-3 (ref 'the Home Pad return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove', 'ood_lexical', 'ood_pattern'] hard_sets=['hard_unseen_lexical', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A337 `D00011.t01` (train, turn 1)

- **utterance**: Keep on the red pickup: follow it along Iron Corridor.
- **step**: ADD task track @ R-IRON (declares R-IRON) params={'subject': 'the red pickup'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A338 `D00011.t02` (train, turn 2)

- **utterance**: Get the medical kit over to Waypoint One: deliver it there.
- **step**: ADD task deliver @ W-ONE (declares W-ONE) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A339 `D00011.t03` (train, turn 3)

- **utterance**: Make it the highest priority.
- **step**: MODIFY T-2 rank=1 (ref 'it')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A340 `D00011.t04` (train, turn 4)

- **utterance**: Return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A341 `D00011.t05` (train, turn 5)

- **utterance**: Actually, make the Iron Corridor tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Iron Corridor tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A342 `D00011.t06` (train, turn 6)

- **utterance**: Drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A343 `D00043.t01` (train, turn 1)

- **utterance**: Track the tractor along Route Blue (also known as the blue corridor).
- **step**: ADD task track @ R-BLUE (declares R-BLUE) params={'subject': 'the tractor'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A344 `D00043.t02` (train, turn 2)

- **utterance**: Drop off the medical kit to Waypoint Two.
- **step**: ADD task deliver @ W-TWO (declares W-TWO) params={'payload': 'the medical kit'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A345 `D00043.t03` (train, turn 3)

- **utterance**: Make that the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A346 `D00043.t04` (train, turn 4)

- **utterance**: When that is done, return to Base Camp by 11:00.
- **step**: ADD task return_to_base @ S-BASE-CAMP (declares S-BASE-CAMP) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A347 `D00043.t05` (train, turn 5)

- **utterance**: Make the Route Blue tracking the secondary target.
- **step**: MODIFY T-1 rank=2 (ref 'the Route Blue tracking')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A348 `D00043.t06` (train, turn 6)

- **utterance**: Forget it, drop the Base Camp return.
- **step**: REMOVE T-3 (ref 'the Base Camp return')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A349 `D00057.t01` (dev, turn 1)

- **utterance**: I want you to survey Reservoir Field.
- **step**: ADD task survey @ Z-RESERVOIR (declares Z-RESERVOIR)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A350 `D00057.t02` (dev, turn 2)

- **utterance**: Refuel at Reservoir Field.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A351 `D00057.t03` (dev, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A352 `D00057.t04` (dev, turn 4)

- **utterance**: Also, search Ore Warehouse.
- **step**: ADD task search @ S-ORE (declares S-ORE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A353 `D00057.t05` (dev, turn 5)

- **utterance**: Refuel at Ore Warehouse.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A354 `D00057.t06` (dev, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A355 `D00025.t01` (test, turn 1)

- **utterance**: Also, look for Sector 31.
- **step**: ADD task search @ Z-31 (declares Z-31)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A356 `D00025.t02` (test, turn 2)

- **utterance**: Paint Sector 31.
- **step**: UNSUPPORTED action 'paint'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A357 `D00025.t03` (test, turn 3)

- **utterance**: Copy, carry on.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A358 `D00025.t04` (test, turn 4)

- **utterance**: Cliff Station: examine.
- **step**: ADD task inspect @ S-CLIFF (declares S-CLIFF)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A359 `D00025.t05` (test, turn 5)

- **utterance**: Evacuate Cliff Station.
- **step**: UNSUPPORTED action 'evacuate'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported', 'ood_lexical'] hard_sets=['hard_unsupported', 'hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A360 `D00025.t06` (test, turn 6)

- **utterance**: Roger, no change.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A361 `D00009.t01` (train, turn 1)

- **utterance**: Also, inspect Zone H.
- **step**: ADD task inspect @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A362 `D00009.t02` (train, turn 2)

- **utterance**: Deploy the ground robots to Zone H.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A363 `D00009.t03` (train, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A364 `D00009.t04` (train, turn 4)

- **utterance**: Scan Pump House.
- **step**: ADD task survey @ S-PUMP-HOUSE (declares S-PUMP-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A365 `D00009.t05` (train, turn 5)

- **utterance**: Deploy the ground robots to Pump House.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A366 `D00009.t06` (train, turn 6)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A367 `D00041.t01` (train, turn 1)

- **utterance**: Also, survey Vineyard Area.
- **step**: ADD task survey @ Z-VINEYARD (declares Z-VINEYARD)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A368 `D00041.t02` (train, turn 2)

- **utterance**: Refuel at Vineyard Area.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A369 `D00041.t03` (train, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A370 `D00041.t04` (train, turn 4)

- **utterance**: Also, inspect Timber Warehouse.
- **step**: ADD task inspect @ S-TIMBER (declares S-TIMBER)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A371 `D00041.t05` (train, turn 5)

- **utterance**: Refuel at Timber Warehouse.
- **step**: UNSUPPORTED action 'refuel at'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 2->2
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### A372 `D00041.t06` (train, turn 6)

- **utterance**: Fine, keep that plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 2->2
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

## Self-consistency repeats (answer blind; do not look up part A)

### R001 `D00062.t02` (dev, turn 2)

- **utterance**: Also, watch Sector 22.
- **step**: ADD task monitor @ Z-22 (declares Z-22)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R002 `D00013.t06` (train, turn 6)

- **utterance**: Actually, make the Paddock Area survey the lowest priority.
- **step**: MODIFY T-1 rank=last (ref 'the Paddock Area survey')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R003 `D00044.t03` (train, turn 3)

- **utterance**: Start the Pump House search after the Zone I inspection.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R004 `D00009.t02` (train, turn 2)

- **utterance**: Deploy the ground robots to Zone H.
- **step**: UNSUPPORTED action 'deploy the ground robots to'
- **gold**: op=ADD ops=['ADD'] resolution=UNSUPPORTED_REQUEST conflicts=[] transition=NOT_APPLIED state 1->1
- **labels**: categories=['unsupported'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R005 `D00024.t02` (test, turn 2)

- **utterance**: Introduce Dune Area as a new zone.
- **step**: DECLARE entity Z-DUNE (zone)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['entity_declaration'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R006 `D00053.t06` (dev, turn 6)

- **utterance**: Make the Sector 22 monitoring the lowest priority now.
- **step**: MODIFY T-3 rank=last (ref 'the Sector 22 monitoring')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'priority_update'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R007 `D00041.t03` (train, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R008 `D00009.t01` (train, turn 1)

- **utterance**: Also, inspect Zone H.
- **step**: ADD task inspect @ Z-H (declares Z-H)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R009 `D00010.t03` (train, turn 3)

- **utterance**: Make that one the highest priority now.
- **step**: MODIFY T-2 rank=1 (ref 'that one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'priority_update', 'coreference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R010 `D00029.t04` (test, turn 4)

- **utterance**: Make this one priority 2 now.
- **step**: MODIFY T-3 level=2 (ref 'this one')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=INVALID_REQUEST conflicts=['priority_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['priority_update', 'conflicting_constraint', 'coreference'] hard_sets=['hard_priority', 'hard_contradiction']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R011 `D00051.t01` (dev, turn 1)

- **utterance**: Inspect Zone L (also known as sector lima) and patrol Heath Area.
- **step**: ADD task inspect @ Z-L (declares Z-L) ; ADD task patrol @ Z-HEATH (declares Z-HEATH)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R012 `D00062.t05` (dev, turn 5)

- **utterance**: Forget it, cancel the Hillside Area survey.
- **step**: REMOVE T-1 (ref 'the Hillside Area survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R013 `D00013.t03` (train, turn 3)

- **utterance**: Inspect Sector 4.
- **step**: ADD task inspect @ Z-4 (declares Z-4)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R014 `D00055.t01` (dev, turn 1)

- **utterance**: Please patrol Sector 22.
- **step**: ADD task patrol @ Z-22 (declares Z-22) requires=thermal
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R015 `D00028.t03` (test, turn 3)

- **utterance**: The Customs House inspection comes after the Crater Sector monitoring.
- **step**: ADD dependency T-1 -> T-2
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['temporal_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['dependency', 'temporal_reference', 'conflicting_constraint', 'ood_pattern'] hard_sets=['hard_temporal', 'hard_contradiction', 'hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R016 `D00026.t06` (test, turn 6)

- **utterance**: Redirect the Cable Mast inspection to Sector 36.
- **step**: MODIFY T-2 target -> Z-36 (ref 'the Cable Mast inspection')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 5->6
- **labels**: categories=['modify', 'spatial_reference', 'ood_lexical'] hard_sets=['hard_unseen_lexical']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R017 `D00048.t04` (dev, turn 4)

- **utterance**: Move the Terrace Sector search to Sector 25.
- **step**: MODIFY T-1 target -> Z-25 (ref 'the Terrace Sector search')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['modify', 'spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R018 `D00057.t03` (dev, turn 3)

- **utterance**: Okay, keep the previous plan.
- **step**: NO_OP
- **gold**: op=NO_OP ops=['NO_OP'] resolution=VALID conflicts=[] transition=NO_CHANGE state 1->1
- **labels**: categories=['no_op'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R019 `D00031.t01` (test, turn 1)

- **utterance**: Next up, Relay Area needs a inspection.
- **step**: ADD task inspect @ Z-RELAY (declares Z-RELAY)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'ood_pattern'] hard_sets=['hard_unseen_pattern']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R020 `D00043.t01` (train, turn 1)

- **utterance**: Track the tractor along Route Blue (also known as the blue corridor).
- **step**: ADD task track @ R-BLUE (declares R-BLUE) params={'subject': 'the tractor'}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R021 `D00047.t03` (train, turn 3)

- **utterance**: Please survey Zone C.
- **step**: ADD task survey @ Z-C
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['task_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R022 `D00032.t05` (train, turn 5)

- **utterance**: Forget it, drop the Timber Warehouse survey.
- **step**: REMOVE T-2 (ref 'the Timber Warehouse survey')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R023 `D00019.t01` (test, turn 1)

- **utterance**: Survey Zone U and patrol Delta Field.
- **step**: ADD task survey @ Z-U (declares Z-U) ; ADD task patrol @ Z-DELTA (declares Z-DELTA)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'compound'] hard_sets=['hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R024 `D00047.t05` (train, turn 5)

- **utterance**: Please survey Zone C as backup.
- **step**: ADD task survey @ Z-C role=backup
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R025 `D00014.t03` (train, turn 3)

- **utterance**: Basin Field is north of Paddock Area.
- **step**: ADD relation Z-BASIN north_of Z-PADDOCK
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R026 `D00029.t01` (test, turn 1)

- **utterance**: The highest priority: search Zone S (also known as sector sierra).
- **step**: ADD task search @ Z-S (declares Z-S) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=['hard_priority', 'hard_compound']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R027 `D00045.t01` (train, turn 1)

- **utterance**: Inspect Zone H and make it the top priority.
- **step**: ADD task inspect @ Z-H (declares Z-H) rank=1
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'priority_update', 'compound'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R028 `D00038.t04` (train, turn 4)

- **utterance**: Do the Sector 3 monitoring only after the Signal Mast inspection.
- **step**: ADD dependency T-2 -> T-1
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['dependency_conflict'] transition=NOT_APPLIED state 3->3
- **labels**: categories=['dependency', 'conflicting_constraint'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R029 `D00012.t02` (train, turn 2)

- **utterance**: Rail Yard: monitor from 09:00 to 09:30.
- **step**: ADD task monitor @ S-RAIL-YARD (declares S-RAIL-YARD) window={'start_s': 32400, 'end_s': 34200}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R030 `D00050.t04` (dev, turn 4)

- **utterance**: Override that restriction.
- **step**: OVERRIDE C-1 (ref 'that restriction')
- **gold**: op=OVERRIDE ops=['OVERRIDE'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['override'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R031 `D00017.t05` (test, turn 5)

- **utterance**: Actually, make the ivory corridor the highest priority.
- **step**: MODIFY T-3 rank=1 (ref 'the ivory corridor')
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['modify', 'priority_update', 'alias'] hard_sets=['hard_priority']
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R032 `D00016.t05` (test, turn 5)

- **utterance**: Forget it, drop the Cable Mast patrol.
- **step**: REMOVE T-2 (ref 'the Cable Mast patrol')
- **gold**: op=REMOVE ops=['REMOVE'] resolution=VALID conflicts=[] transition=COMMITTED state 4->5
- **labels**: categories=['remove'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R033 `D00009.t04` (train, turn 4)

- **utterance**: Scan Pump House.
- **step**: ADD task survey @ S-PUMP-HOUSE (declares S-PUMP-HOUSE)
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 1->2
- **labels**: categories=['simple_add'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R034 `D00052.t03` (dev, turn 3)

- **utterance**: Keep the Zone Q inspection from 12:00 to 13:00.
- **step**: MODIFY T-1 window replace TW-1 {'start_s': 43200, 'end_s': 46800}
- **gold**: op=MODIFY ops=['MODIFY'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['modify', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R035 `D00059.t04` (dev, turn 4)

- **utterance**: Return to Forward Base by 11:00.
- **step**: ADD task return_to_base @ S-FORWARD-BASE (declares S-FORWARD-BASE) window={'end_s': 39600}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 3->4
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R036 `D00012.t01` (train, turn 1)

- **utterance**: Inspect Sector 6 from 12:00 to 13:00.
- **step**: ADD task inspect @ Z-6 (declares Z-6) window={'start_s': 43200, 'end_s': 46800}
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 0->1
- **labels**: categories=['simple_add', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R037 `D00056.t03` (dev, turn 3)

- **utterance**: Zone N is inside Zone K.
- **step**: ADD relation Z-N inside Z-K
- **gold**: op=ADD ops=['ADD'] resolution=VALID conflicts=[] transition=COMMITTED state 2->3
- **labels**: categories=['spatial_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

### R038 `D00050.t03` (dev, turn 3)

- **utterance**: Fly to Moor Field for 30 seconds.
- **step**: ADD task traverse @ Z-MOOR window={'duration_s': 30}
- **gold**: op=ADD ops=['ADD'] resolution=INVALID_REQUEST conflicts=['constraint_conflict'] transition=NOT_APPLIED state 2->2
- **labels**: categories=['conflicting_constraint', 'temporal_reference'] hard_sets=[]
- **answers** (Y/N/NA per question): Q1=__ Q2=__ Q3=__ Q4=__ Q5=__ Q6=__ Q7=__ Q8=__ Q9=__  **note**: 

