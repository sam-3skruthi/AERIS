"""AERIS design tokens and CSS: deep-navy aerospace research operations interface.

No gradients, glows, fake telemetry or decorative effects. Every dynamic string that reaches
``unsafe_allow_html`` must go through ``components.esc``.
"""

BG = "#0B1220"
SURFACE = "#131C2E"
ELEVATED = "#1A2439"
BORDER = "#26334A"
TEXT = "#E6EDF6"
TEXT_2 = "#97A6BC"
CYAN = "#3FB8CC"
SUCCESS = "#3FBF8F"
WARNING = "#E5A94B"
ERROR = "#E5707A"
NEUTRAL = "#97A6BC"

# Status semantics: ok = committed, warn = clarification/warning, err = rejected/invalid,
# muted = no change / informational.
KIND_COLOR = {
    "ok": SUCCESS, "info": CYAN, "warn": WARNING, "err": ERROR, "muted": NEUTRAL,
}  # fmt: skip

CSS = f"""
<style>
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{
  background:{BG}; color:{TEXT}; }}
.block-container {{ padding-top:3.4rem; padding-bottom:3rem; max-width:1180px; }}
[data-testid="stSidebar"] {{ background:{SURFACE}; border-right:1px solid {BORDER}; }}
[data-testid="stForm"], [data-testid="stExpander"] {{
  background:{SURFACE}; border:1px solid {BORDER}; border-radius:10px; }}
.stTextInput input, .stTextArea textarea {{ background:{BG} !important; font-size:1rem; }}
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {{
  border:1px solid {BORDER}; border-radius:6px; font-weight:500; }}
[data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"], .stButton > button[kind="primary"] {{
  background:{CYAN}; color:#06121A; border-color:{CYAN}; }}
[data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"] p,
.stButton > button[kind="primary"] p {{ color:#06121A; }}
/* navigation: horizontal radio rendered as a tab strip */
div[role="radiogroup"][aria-label="aeris-nav"] {{ gap:4px; flex-wrap:wrap; border-bottom:1px solid {BORDER};
  padding-bottom:8px; margin-bottom:6px; width:100%; }}
div[role="radiogroup"][aria-label="aeris-nav"] label[data-testid="stRadioOption"] {{
  border:1px solid transparent; padding:6px 14px; border-radius:6px; margin:0; }}
div[role="radiogroup"][aria-label="aeris-nav"] label[data-testid="stRadioOption"][data-selected="true"] {{
  background:{ELEVATED}; border-color:{CYAN}; }}
div[role="radiogroup"][aria-label="aeris-nav"] label[data-testid="stRadioOption"] > div > div:first-child {{ display:none; }}
/* AERIS components */
.aeris-brand {{ font-weight:700; letter-spacing:.16em; font-size:1.35rem; }}
.aeris-brand span {{ color:{CYAN}; }}
.aeris-purpose {{ color:{TEXT}; font-size:.98rem; line-height:1.5; max-width:900px; margin:2px 0 2px 0; }}
.aeris-scope {{ color:{TEXT_2}; font-size:.8rem; margin-bottom:8px; }}
.aeris-h {{ font-size:1.05rem; font-weight:600; margin:22px 0 4px 0; }}
.aeris-hint {{ color:{TEXT_2}; font-size:.85rem; margin:0 0 10px 0; }}
.aeris-stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:10px; margin:12px 0 4px; }}
.aeris-stat {{ background:{SURFACE}; border:1px solid {BORDER}; border-radius:10px; padding:10px 14px; }}
.aeris-stat .k {{ color:{TEXT_2}; font-size:.7rem; letter-spacing:.08em; text-transform:uppercase; }}
.aeris-stat .v {{ font-size:1.5rem; font-weight:600; font-variant-numeric:tabular-nums; }}
.aeris-card {{ background:{SURFACE}; border:1px solid {BORDER}; border-radius:10px; padding:14px 16px; margin:8px 0; }}
.aeris-card .title {{ font-weight:600; font-size:.98rem; }}
.aeris-outcome {{ border-left:5px solid; }}
.aeris-outcome .headline {{ font-size:1.2rem; font-weight:650; margin:6px 0 2px; }}
.aeris-outcome .sect {{ color:{TEXT_2}; font-size:.7rem; letter-spacing:.08em; text-transform:uppercase; margin:12px 0 3px; }}
.aeris-outcome ul {{ margin:0; padding-left:1.1rem; }}
.aeris-outcome li {{ margin:2px 0; font-size:.92rem; }}
.aeris-quote {{ color:{TEXT_2}; font-size:.9rem; }}
.aeris-row {{ display:flex; justify-content:space-between; gap:12px; padding:6px 0; border-bottom:1px solid {BORDER}; font-size:.88rem; }}
.aeris-row:last-child {{ border-bottom:0; }}
.aeris-k {{ color:{TEXT_2}; }} .aeris-v {{ text-align:right; word-break:break-word; }}
.aeris-mono {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:.82rem; }}
.aeris-muted {{ color:{TEXT_2}; }}
.aeris-chip {{ display:inline-block; padding:1px 9px; border-radius:999px; border:1px solid; font-size:.72rem;
  font-weight:600; letter-spacing:.03em; white-space:nowrap; }}
.aeris-step {{ display:flex; gap:14px; background:{SURFACE}; border:1px solid {BORDER}; border-radius:10px; padding:12px 16px; margin:8px 0; }}
.aeris-step .n {{ color:{CYAN}; font-weight:700; font-size:1.1rem; min-width:1.2rem; }}
.aeris-banner {{ border:1px solid {WARNING}; border-radius:10px; padding:10px 14px; background:{SURFACE}; margin:10px 0; }}
.aeris-note {{ border-left:3px solid {CYAN}; padding:5px 12px; color:{TEXT_2}; font-size:.86rem; margin:8px 0; }}
.aeris-warn {{ border-left:3px solid {WARNING}; padding:7px 12px; font-size:.88rem; margin:8px 0; background:{SURFACE}; }}
@media (max-width:640px) {{ .aeris-row {{ flex-direction:column; gap:2px; }} .aeris-v {{ text-align:left; }} }}
</style>
"""
