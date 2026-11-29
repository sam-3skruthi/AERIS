"""Small HTML helpers. ALL dynamic text is escaped here; never interpolate raw strings elsewhere."""

import html
from collections.abc import Iterable, Mapping
from typing import Any

import streamlit as st

from missionstate.ui.aeris import theme
from missionstate.ui.aeris import view_models as vm


def esc(value: object) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def html_block(markup: str) -> None:
    """Render trusted, already-escaped markup."""
    st.markdown(markup, unsafe_allow_html=True)


def chip(label: object, kind: str = "muted") -> str:
    color = theme.KIND_COLOR.get(kind, theme.TEXT_2)
    return (
        f'<span class="aeris-chip" style="color:{color};border-color:{color}">{esc(label)}</span>'
    )


def heading(title: str, hint: str = "") -> None:
    sub = f'<div class="aeris-hint">{esc(hint)}</div>' if hint else ""
    html_block(f'<div class="aeris-h">{esc(title)}</div>{sub}')


def rows(pairs: Iterable[tuple[str, object]], *, mono_values: bool = False) -> None:
    cls = "aeris-v aeris-mono" if mono_values else "aeris-v"
    body = "".join(
        f'<div class="aeris-row"><span class="aeris-k">{esc(k)}</span><span class="{cls}">{esc(v)}</span></div>'
        for k, v in pairs
    )
    html_block(body or '<span class="aeris-muted">none</span>')


def stats(pairs: Iterable[tuple[str, object]]) -> None:
    body = "".join(
        f'<div class="aeris-stat"><div class="k">{esc(k)}</div><div class="v">{esc(v)}</div></div>'
        for k, v in pairs
    )
    html_block(f'<div class="aeris-stats">{body}</div>')


def note(text: str, warn: bool = False) -> None:
    html_block(f'<div class="{"aeris-warn" if warn else "aeris-note"}">{esc(text)}</div>')


def empty(text: str) -> None:
    html_block(f'<div class="aeris-muted" style="padding:8px 0">{esc(text)}</div>')


def table(data: list[Mapping[str, Any]] | list[dict[str, Any]], **kw: Any) -> None:
    if not data:
        empty("None.")
        return
    st.dataframe(data, hide_index=True, width="stretch", **kw)


def bullet_list(items: Iterable[str]) -> str:
    return "<ul>" + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>"


def outcome_card(rec: dict[str, Any], state: dict[str, Any]) -> None:
    """Status, instruction, whether the state changed, why, and what changed."""
    s = vm.outcome_summary(rec, state)
    color = theme.KIND_COLOR[s["kind"]]
    parts = [
        f'<div class="aeris-card aeris-outcome" style="border-left-color:{color}">',
        f'{chip(s["label"], s["kind"])} <span class="aeris-quote">Turn {rec["turn_id"]}: “{esc(rec["utterance"])}”</span>',
        f'<div class="headline">{esc(s["headline"])}</div>',
        f"<div>{esc(s['state_line'])}</div>",
        f'<div class="sect">Why</div>{bullet_list(s["why"])}',
    ]
    if s["changes"]:
        parts.append(f'<div class="sect">What changed</div>{bullet_list(s["changes"])}')
    if s["next_step"]:
        parts.append(f'<div class="sect">What you can do</div><div>{esc(s["next_step"])}</div>')
    parts.append("</div>")
    html_block("".join(parts))


def task_cards(board: list[dict[str, Any]]) -> None:
    for t in board:
        tags = ""
        if t["priority"]:
            tags += " " + chip(f"priority {t['priority']}", "info")
        if t["role"] == "backup":
            tags += " " + chip("backup", "muted")
        details = [("UAVs", ", ".join(t["uavs"]) or "none assigned")]
        if t["restrictions"]:
            details.append(("Active restrictions on this place", "; ".join(t["restrictions"])))
        if t["timing"]:
            details.append(("Timing", "; ".join(t["timing"])))
        if t["after"]:
            details.append(("Starts after", "; ".join(t["after"])))
        body = "".join(
            f'<div class="aeris-row"><span class="aeris-k">{esc(k)}</span><span class="aeris-v">{esc(v)}</span></div>'
            for k, v in details
        )
        html_block(
            f'<div class="aeris-card"><div class="title"><span class="aeris-mono aeris-muted">{esc(t["id"])}</span> '
            f"{esc(t['title'])}{tags}</div>{body}</div>"
        )
