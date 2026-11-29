"""AeroNLP shared visual theme + small HTML component helpers (one place for all CSS)."""

import html
from typing import Any

import streamlit as st

PALETTE = {
    "bg": "#0b1220", "panel": "#111a2e", "panel2": "#16213a", "border": "#24324f",
    "text": "#e6edf7", "muted": "#8b9bb8", "cyan": "#22d3ee", "blue": "#3b82f6",
    "green": "#22c55e", "amber": "#f59e0b", "red": "#ef4444", "grey": "#64748b",
}  # fmt: skip
KIND_COLOR = {
    "ok": PALETTE["green"], "warn": PALETTE["amber"], "err": PALETTE["red"],
    "info": PALETTE["cyan"], "idle": PALETTE["grey"],
}  # fmt: skip

CSS = """
<style>
:root { --bg:#0b1220; --panel:#111a2e; --panel2:#16213a; --border:#24324f; --text:#e6edf7;
        --muted:#8b9bb8; --cyan:#22d3ee; --blue:#3b82f6; --green:#22c55e; --amber:#f59e0b;
        --red:#ef4444; --grey:#64748b; }
.stApp { background: var(--bg); }
[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 1.6rem; max-width: 1500px; }
h1,h2,h3,h4 { letter-spacing: -0.01em; }
/* sidebar */
[data-testid="stSidebar"] { background: var(--panel); border-right: 1px solid var(--border); }
[data-testid="stSidebar"] .stButton > button {
  width: 100%; justify-content: flex-start; text-align: left; border-radius: 8px;
  border: 1px solid transparent; background: transparent; color: var(--muted);
  padding: .5rem .75rem; transition: all .15s ease; }
[data-testid="stSidebar"] .stButton > button:hover {
  background: var(--panel2); color: var(--text); border-color: var(--border); }
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
  background: rgba(34,211,238,.12); color: var(--cyan); border-color: rgba(34,211,238,.45); }
.brand { display:flex; align-items:center; gap:.6rem; margin:.2rem 0 1rem; }
.brand .logo { width:34px; height:34px; border-radius:9px; display:grid; place-items:center;
  background: linear-gradient(135deg,#0891b2,#3b82f6); font-size:18px; }
.brand .name { font-weight:700; font-size:1.15rem; }
.brand .tag { color:var(--muted); font-size:.72rem; margin-top:-2px; }
.side-card { background: var(--panel2); border:1px solid var(--border); border-radius:10px;
  padding:.65rem .8rem; margin:.4rem 0; font-size:.82rem; }
.side-card .k { color:var(--muted); font-size:.7rem; text-transform:uppercase; letter-spacing:.06em; }
/* header */
.page-head { display:flex; justify-content:space-between; align-items:flex-start; gap:1rem;
  flex-wrap:wrap; padding-bottom:.9rem; margin-bottom:.8rem; border-bottom:1px solid var(--border); }
.page-head h1 { font-size:1.55rem; margin:0; padding:0; }
.page-head .desc { color:var(--muted); font-size:.9rem; margin-top:.2rem; }
.head-meta { display:flex; gap:.45rem; flex-wrap:wrap; align-items:center; }
/* badges */
.badge { display:inline-flex; align-items:center; gap:.35rem; padding:.18rem .6rem; border-radius:999px;
  font-size:.74rem; font-weight:600; border:1px solid; white-space:nowrap; }
.badge.ok { color:var(--green); border-color:rgba(34,197,94,.45); background:rgba(34,197,94,.1); }
.badge.warn { color:var(--amber); border-color:rgba(245,158,11,.45); background:rgba(245,158,11,.1); }
.badge.err { color:var(--red); border-color:rgba(239,68,68,.45); background:rgba(239,68,68,.1); }
.badge.info { color:var(--cyan); border-color:rgba(34,211,238,.45); background:rgba(34,211,238,.1); }
.badge.idle { color:var(--muted); border-color:var(--border); background:rgba(100,116,139,.12); }
.dot { width:7px; height:7px; border-radius:50%; background:currentColor; display:inline-block; }
/* metric cards */
.mcard { background:var(--panel); border:1px solid var(--border); border-left:3px solid var(--cyan);
  border-radius:10px; padding:.8rem 1rem; height:100%; transition: border-color .15s, transform .15s; }
.mcard:hover { border-color: var(--cyan); transform: translateY(-1px); }
.mcard.ok { border-left-color:var(--green); } .mcard.warn { border-left-color:var(--amber); }
.mcard.err { border-left-color:var(--red); } .mcard.idle { border-left-color:var(--grey); }
.mcard .l { color:var(--muted); font-size:.72rem; text-transform:uppercase; letter-spacing:.06em; }
.mcard .v { font-size:1.65rem; font-weight:700; line-height:1.25; }
.mcard .s { color:var(--muted); font-size:.76rem; }
/* pipeline */
.pipe { display:grid; grid-template-columns:repeat(6,1fr); gap:.5rem; margin:.5rem 0 1rem; }
@media (max-width: 900px) { .pipe { grid-template-columns:repeat(2,1fr); } }
.stage { background:var(--panel); border:1px solid var(--border); border-top:3px solid var(--grey);
  border-radius:10px; padding:.6rem .7rem; min-height:92px; }
.stage .n { color:var(--muted); font-size:.68rem; letter-spacing:.06em; text-transform:uppercase; }
.stage .t { font-weight:600; font-size:.88rem; margin:.1rem 0; }
.stage .d { color:var(--muted); font-size:.76rem; word-break:break-word; }
.stage.ok { border-top-color:var(--green); } .stage.warn { border-top-color:var(--amber); }
.stage.err { border-top-color:var(--red); } .stage.info { border-top-color:var(--cyan); }
.stage.idle { opacity:.55; }
/* misc */
.empty { border:1px dashed var(--border); border-radius:12px; padding:1.6rem; text-align:center;
  color:var(--muted); background:rgba(17,26,46,.5); }
.empty b { color:var(--text); display:block; margin-bottom:.25rem; }
.banner { border-radius:10px; padding:.75rem 1rem; border:1px solid; margin:.3rem 0 .8rem; }
.banner.ok { background:rgba(34,197,94,.08); border-color:rgba(34,197,94,.45); }
.banner.warn { background:rgba(245,158,11,.08); border-color:rgba(245,158,11,.45); }
.banner.err { background:rgba(239,68,68,.08); border-color:rgba(239,68,68,.45); }
.banner.info { background:rgba(34,211,238,.07); border-color:rgba(34,211,238,.4); }
.sec { color:var(--muted); font-size:.78rem; text-transform:uppercase; letter-spacing:.08em;
  margin:1.1rem 0 .4rem; }
.cmd { font-family: ui-monospace, Menlo, monospace; background:var(--panel2);
  border:1px solid var(--border); border-radius:8px; padding:.5rem .7rem; }
[data-testid="stTabs"] button[aria-selected="true"] { color: var(--cyan); }
[data-testid="stExpander"] { border:1px solid var(--border); border-radius:10px; background:var(--panel); }
[data-testid="stVerticalBlockBorderWrapper"] { border-radius:12px; }
.stButton > button, .stDownloadButton > button { transition: all .15s ease; border-radius:8px; }
</style>
"""


def inject() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def esc(x: Any) -> str:
    return html.escape(str(x))


def md(s: str) -> None:
    st.markdown(s, unsafe_allow_html=True)


def badge(text: str, kind: str = "idle", dot: bool = True) -> str:
    d = '<span class="dot"></span>' if dot else ""
    return f'<span class="badge {kind}">{d}{esc(text)}</span>'


def metric_card(label: str, value: Any, sub: str = "", kind: str = "") -> str:
    s = f'<div class="s">{esc(sub)}</div>' if sub else ""
    return (f'<div class="mcard {kind}"><div class="l">{esc(label)}</div>'
            f'<div class="v">{esc(value)}</div>{s}</div>')  # fmt: skip


def metric_row(items: list[tuple[str, Any, str, str]]) -> None:
    """items: (label, value, sub, kind)."""
    for col, (label, value, sub, kind) in zip(st.columns(len(items)), items, strict=True):
        col.markdown(metric_card(label, value, sub, kind), unsafe_allow_html=True)


def section(title: str) -> None:
    md(f'<div class="sec">{esc(title)}</div>')


def empty_state(title: str, body: str = "") -> None:
    md(f'<div class="empty"><b>{esc(title)}</b>{esc(body)}</div>')


def banner(kind: str, title: str, body: str = "") -> None:
    b = f"<div style='color:var(--muted);font-size:.86rem'>{esc(body)}</div>" if body else ""
    md(f'<div class="banner {kind}"><b>{esc(title)}</b>{b}</div>')


def pipeline(stages: list[tuple[str, str, str, str]]) -> None:
    """stages: (title, detail, kind, number-label)."""
    cells = "".join(
        f'<div class="stage {k}"><div class="n">{esc(n)}</div><div class="t">{esc(t)}</div>'
        f'<div class="d">{esc(d)}</div></div>' for t, d, k, n in stages
    )  # fmt: skip
    md(f'<div class="pipe">{cells}</div>')


def style_fig(fig: Any, height: int = 320) -> Any:
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font={"color": PALETTE["text"], "size": 12}, margin={"l": 10, "r": 10, "t": 30, "b": 10},
        colorway=[PALETTE["cyan"], PALETTE["blue"], PALETTE["amber"], PALETTE["green"],
                  PALETTE["red"], "#a78bfa"],
        legend={"orientation": "h", "y": -0.2},
    )  # fmt: skip
    fig.update_xaxes(gridcolor="#1c2944", zerolinecolor="#1c2944")
    fig.update_yaxes(gridcolor="#1c2944", zerolinecolor="#1c2944")
    return fig
