# Writing operator instructions for a UAV mission assistant (contributor brief)

Thank you for helping. You are writing the **operator's side** of short conversations with a system
that keeps track of a drone mission. You will not see the system, and you will not be shown any
example sentences — that is deliberate, because we are testing whether the system copes with the way
people actually write, not with phrasing we invented.

## What the system can keep track of
- **Tasks** a drone can be given: survey, inspect, patrol, monitor, search, track, deliver, hold,
  return to base, traverse (fly along) — applied to a **place**.
- **Places**: zones, areas, routes, waypoints and structures, referred to by name (you invent the names).
- **Drones / sensors**: named units such as "UAV-1" that you can assign to a task.
- **Restrictions**: e.g. not entering a place, staying within a place, altitude or speed limits,
  no-fly time windows, keeping a distance, maximum duration.
- **Priorities**, **time windows**, and the **order** tasks should happen in.

It cannot do anything else. Ground vehicles, refuelling, taking photographs for social media,
contacting air traffic control and so on are all outside it — and we *want* a few instructions like
that, so we can check it says so instead of pretending.

## How to write
1. Open `scenarios.csv` and pick a scenario row. It describes a *situation*, not words to use.
2. Write a short conversation of **4 to 6 instructions**, in order, as if you were running the mission.
3. Write the way you would actually type or speak. Contractions, typos you would really make,
   informal phrasing, politeness, hesitation — all welcome. Do not try to write "cleanly".
4. **Refer back to earlier things the way you naturally would**, rather than repeating the full
   name of a task or place every time.
5. Somewhere across your conversations, please include a few instructions that are:
   - **genuinely ambiguous** — two similar jobs are running and your instruction does not make
     clear which of them you mean;
   - **contradictory** — you earlier ruled a place out, and now you order a flight into it;
   - **impossible for this system** — see the list above;
   - **a non-change** — you are content with the current plan and say so.
6. Do not write anything you would not be willing to have published, and do not include real names,
   real places you want kept private, or any personal information.

## What to put in the file
Fill in `collected/<your_id>.csv` with one row per instruction:

| column | meaning |
|---|---|
| `dialogue_id` | your id plus a number, e.g. `C1-03` — the same for every turn of one conversation |
| `turn_id` | 1, 2, 3 … within that conversation |
| `utterance` | exactly what you would say to the system |
| `situation` | (first turn only) one line describing the situation you had in mind |

Please do **not** write what you think the right answer is — labelling is a separate job done by
other people. Just write the instructions.

If you are unsure whether something is allowed, write it anyway and mention it in `situation`.
Uncertain cases are the most useful ones.
