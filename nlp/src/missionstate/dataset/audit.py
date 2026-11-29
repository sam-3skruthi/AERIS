"""Gold / realization audit chain (STEP 7, owner point 7).

For a sample of examples, prints every link of the independence chain:

    structured gold step -> gold semantics (canonical request) -> expected state/diff
    -> natural-language realization -> resolver output (from gold raw turn)
    -> replayed state -> equality result (and the rule-interpreter text replay)

so a human can verify that gold is defined by the step, executed by the engine,
and that the resolver merely *agrees* (or not) with it.
"""

import random
from dataclasses import replace

from missionstate.context import ContextResolver, SessionContext
from missionstate.dataset.schema import DialogueRecord
from missionstate.dataset.validate import canonical_request, execute
from missionstate.parsing import ParserError, RuleBasedInterpreter
from missionstate.schema.transition import StateDiff
from missionstate.schema.update import UpdateRequest

RESOLVER = ContextResolver()
RULES = RuleBasedInterpreter()


def _diff_text(d: StateDiff) -> str:
    parts = []
    if d.added:
        parts.append("+" + ",".join(d.added))
    if d.removed:
        parts.append("-" + ",".join(d.removed))
    for c in d.changed:
        ch = ", ".join(f"{f.path}: {f.before!r}->{f.after!r}" for f in c.changes)
        parts.append(f"~{c.object_id}({ch})")
    return " ".join(parts) or "(none)"


def _request_text(r: UpdateRequest) -> str:
    p = r.payload
    bits = [f"op={r.operation.value}", f"resolution={r.resolution.value}"]
    if p.new_entities:
        bits.append("entities=" + ",".join(e.entity_id for e in p.new_entities))
    if p.new_tasks:
        bits.append(
            "tasks="
            + ",".join(
                f"{t.task_id}:{t.action.value}@{t.target}:p{t.priority}" for t in p.new_tasks
            )
        )
    if p.new_constraints:
        bits.append(
            "constraints=" + ",".join(f"{c.kind.value}@{c.target}" for c in p.new_constraints)
        )
    if p.task_changes:
        bits.append(
            "changes="
            + ",".join(
                f"{c.task_id}:{c.model_dump(exclude_none=True, exclude={'task_id'})}"
                for c in p.task_changes
            )
        )
    if p.new_temporal:
        bits.append(
            "windows="
            + ",".join(
                f"{w.subject_id}:{w.window.model_dump(exclude_none=True)}" for w in p.new_temporal
            )
        )
    if p.temporal_changes:
        bits.append(
            "window_changes="
            + ",".join(
                f"{w.temporal_id}:{w.window.model_dump(exclude_none=True)}"
                for w in p.temporal_changes
            )
        )
    if p.new_dependencies:
        bits.append(
            "deps="
            + ",".join(
                f"{d.predecessor_task_id}->{d.successor_task_id}" for d in p.new_dependencies
            )
        )
    if p.new_resources:
        bits.append(
            "resources="
            + ",".join(
                f"{x.resource_id}{x.capabilities}->{x.assigned_task_ids}" for x in p.new_resources
            )
        )
    if p.new_relations:
        bits.append(
            "relations="
            + ",".join(f"{x.subject_id} {x.relation.value} {x.object_id}" for x in p.new_relations)
        )
    if p.remove_ids:
        bits.append("remove=" + ",".join(p.remove_ids))
    if p.override_ids:
        bits.append("override=" + ",".join(p.override_ids))
    if r.unsupported_concepts:
        bits.append(f"unsupported={r.unsupported_concepts}")
    if r.conflicts:
        bits.append("conflicts=" + ",".join(f"{c.type.value}{c.subject_ids}" for c in r.conflicts))
    return " ".join(bits)


def audit_markdown(records: list[DialogueRecord], sample: int = 12, seed: int = 0) -> str:
    rng = random.Random(seed)
    chosen = rng.sample(records, min(sample, len(records)))
    lines = [
        "# Gold / realization audit chain",
        "",
        f"Sample of {len(chosen)} dialogues (seed {seed}). Every turn shows: structured step -> "
        "gold canonical request -> expected diff/state -> realization -> resolver output -> "
        "replayed state -> equality. Gold never depends on the resolver; the last columns are a "
        "measurement.",
        "",
    ]
    for rec in sorted(chosen, key=lambda r: r.dialogue_id):
        lines += [
            f"## {rec.dialogue_id} — {rec.scenario_family} "
            f"({rec.split.value}, seed {rec.generation_seed})",
            "",
        ]
        r_session = SessionContext.start(rec.states[0].mission_id)
        t_session = SessionContext.start(rec.states[0].mission_id)
        for ex in rec.turns:
            g = ex.gold
            expected = rec.state(g.state_after_version)
            res = RESOLVER.resolve(g.turn_semantic, r_session)
            r_exec = execute(r_session.state, res.request)
            req_eq = canonical_request(res.request) == canonical_request(g.request)
            state_eq = r_exec.state_after == expected
            r_session = res.session.observe(
                r_exec, res.referenced, utterance=ex.realization.utterance
            )
            if r_session.state != expected:
                r_session = replace(r_session, state=expected)
            try:
                turn = RULES.interpret(
                    ex.realization.utterance, ex.turn_id, t_session.interpretation_context()
                )
                t_res = RESOLVER.resolve(turn, t_session)
                t_exec = execute(t_session.state, t_res.request)
                t_session = t_res.session.observe(
                    t_exec, t_res.referenced, utterance=ex.realization.utterance
                )
                text_eq = t_exec.state_after == expected
                verdict = f"{t_exec.validation.value}/{t_exec.outcome.value}"
                text_note = f"{'agree' if text_eq else 'DIFFERS'} ({verdict})"
            except ParserError as err:
                text_note = f"ParserError: {str(err)[:60]}"
            if t_session.state != expected:
                t_session = replace(t_session, state=expected)
            lines += [
                f"### t{ex.turn_id:02d} `{ex.realization.utterance}`",
                "",
                f"1. **step**: {g.step}",
                f"2. **gold request**: {_request_text(g.request)}",
                f"3. **expected**: v{g.state_before_version}->v{g.state_after_version} "
                f"{g.resolution.value}/{g.transition.value} diff {_diff_text(g.diff)}",
                f"4. **realization**: `{ex.realization.template_id}` ({ex.realization.form.value}, "
                f"{ex.realization.template_pool}/{ex.realization.lexicon_pool})",
                f"5. **resolver (from gold raw turn)**: {_request_text(res.request)}",
                f"6. **replayed**: {r_exec.validation.value}/{r_exec.outcome.value} "
                f"v{r_exec.state_after.state_version}",
                f"7. **equality**: request {'EQUAL' if req_eq else 'DIFFERS'}, state "
                f"{'EQUAL' if state_eq else 'DIFFERS'}; text replay (rules): {text_note}",
                "",
            ]
    return "\n".join(lines) + "\n"
