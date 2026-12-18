import json
from datetime import datetime

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.analyzer import analyze_code
from src.security import scan_security
from src.optimizer import optimize_code


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="CodeGuardian AI",
    page_icon="🛡️",
    layout="wide",
)


# ---------------------------------
# DESIGN TOKENS
# ---------------------------------

BG = "#101826"
SURFACE = "#182233"
BORDER = "#263349"
TEXT = "#e6ebf2"
MUTED = "#8b98ad"
ACCENT = "#5fd0b8"
HIGH = "#ff6b6b"
MEDIUM = "#f2b84b"
LOW = "#6fa8ff"


# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {{
    --bg: {BG};
    --surface: {SURFACE};
    --border: {BORDER};
    --text: {TEXT};
    --muted: {MUTED};
    --accent: {ACCENT};
    --high: {HIGH};
    --medium: {MEDIUM};
    --low: {LOW};
}}

html, body, [class*="css"], .stApp {{
    font-family: 'Instrument Sans', system-ui, sans-serif;
}}

.stApp {{ background: var(--bg); }}

header[data-testid="stHeader"] {{ background: transparent; }}

.block-container {{
    max-width: 1180px;
    padding-top: 2.2rem;
    padding-bottom: 4rem;
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: var(--surface);
    border-right: 1px solid var(--border);
}}

/* Wordmark */
.wordmark {{
    font-size: 2.6rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.05;
    color: var(--text);
    margin: 0;
}}
.wordmark span {{ color: var(--accent); }}
.tagline {{
    color: var(--muted);
    font-size: 1.05rem;
    margin: 0.5rem 0 1.6rem 0;
    max-width: 60ch;
}}

/* Section titles */
.section-title {{
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--text);
    margin: 0 0 0.6rem 0;
}}
.section-note {{
    color: var(--muted);
    font-size: 0.9rem;
    margin: -0.3rem 0 0.9rem 0;
}}

/* Editor */
.stTextArea textarea {{
    font-family: 'JetBrains Mono', ui-monospace, monospace !important;
    font-size: 0.88rem !important;
    line-height: 1.55 !important;
    background: #0c121d !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}}
.stTextArea textarea:focus {{
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 1px var(--accent) !important;
}}
.stTextArea label p, .stFileUploader label p {{ color: var(--muted); }}

/* Buttons */
.stButton > button[kind="primary"], .stDownloadButton > button {{
    background: var(--accent);
    color: #0b1a17;
    font-weight: 600;
    border: none;
    border-radius: 10px;
    padding: 0.7rem 1.2rem;
}}
.stButton > button[kind="primary"]:hover, .stDownloadButton > button:hover {{
    background: #7ee0cb;
    color: #0b1a17;
}}
.stButton > button:focus-visible, .stDownloadButton > button:focus-visible {{
    outline: 2px solid var(--text);
    outline-offset: 2px;
}}

/* Summary panel */
.summary {{
    display: flex;
    gap: 2rem;
    align-items: center;
    flex-wrap: wrap;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.6rem 1.8rem;
    margin: 0.4rem 0 1.4rem 0;
}}
.score-ring {{
    width: 132px;
    height: 132px;
    flex: none;
    border-radius: 50%;
    background: conic-gradient(var(--c) calc(var(--p) * 1%), var(--border) 0);
    display: grid;
    place-items: center;
    position: relative;
}}
.score-ring::before {{
    content: "";
    position: absolute;
    inset: 10px;
    border-radius: 50%;
    background: var(--surface);
}}
.score-ring span {{
    position: relative;
    font-size: 2.5rem;
    font-weight: 700;
    letter-spacing: -0.03em;
}}
.verdict {{ flex: 1 1 260px; min-width: 240px; }}
.verdict h3 {{
    margin: 0 0 0.3rem 0;
    font-size: 1.5rem;
    letter-spacing: -0.02em;
    color: var(--text);
}}
.verdict p {{ margin: 0; color: var(--muted); line-height: 1.5; }}

.stats {{
    display: grid;
    grid-template-columns: repeat(5, minmax(84px, 1fr));
    gap: 0.9rem;
    flex: 2 1 420px;
}}
.stat {{
    border-left: 2px solid var(--border);
    padding-left: 0.8rem;
}}
.stat b {{
    display: block;
    font-size: 1.7rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text);
}}
.stat small {{ color: var(--muted); font-size: 0.82rem; }}

/* Severity tiles */
.sev-row {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.9rem;
    margin-bottom: 1.2rem;
}}
.sev {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-top: 3px solid var(--c);
    border-radius: 10px;
    padding: 0.9rem 1rem;
}}
.sev b {{ display: block; font-size: 1.6rem; color: var(--text); }}
.sev small {{ color: var(--muted); }}

/* Badges */
.badge {{
    display: inline-block;
    font-size: 0.78rem;
    font-weight: 600;
    padding: 0.12rem 0.55rem;
    border-radius: 999px;
    border: 1px solid var(--border);
    color: var(--accent);
    margin-right: 0.4rem;
}}

/* Tabs */
button[data-baseweb="tab"] {{
    font-weight: 600;
    color: var(--muted);
}}
button[data-baseweb="tab"][aria-selected="true"] {{ color: var(--text); }}
div[data-baseweb="tab-highlight"] {{ background-color: var(--accent); }}

/* Expanders + dataframes */
div[data-testid="stExpander"] {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
}}
div[data-testid="stDataFrame"] {{
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow: hidden;
}}

/* Empty state */
.empty {{
    border: 1px dashed var(--border);
    border-radius: 14px;
    padding: 2rem;
    color: var(--muted);
    text-align: center;
    margin-top: 1.2rem;
}}


/* Force the dark palette without a theme file */
.stApp, .stApp p, .stApp li, .stApp span, .stApp label,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stCaptionContainer"] {{
    color: var(--text);
}}
.stApp [data-testid="stCaptionContainer"] {{ color: var(--muted); }}
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {{ color: var(--text); }}
div[data-testid="stFileUploaderDropzone"] {{
    background: #0c121d;
    border: 1px dashed var(--border);
    border-radius: 10px;
}}
div[data-testid="stFileUploaderDropzone"] button {{
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
}}
div[data-testid="stAlert"] {{ border-radius: 10px; border: 1px solid var(--border); }}
div[data-testid="stExpander"] summary, div[data-testid="stExpander"] summary p {{
    color: var(--text);
}}
div[data-testid="stCode"], div[data-testid="stCode"] pre {{
    background: #0c121d !important;
    border-radius: 10px;
}}
.stSpinner p {{ color: var(--muted); }}
section[data-testid="stSidebar"] * {{ color: var(--text); }}
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{ color: var(--muted); }}

/* HTML tables (replace canvas dataframes so colours stay consistent) */
.tbl-wrap {{
    overflow-x: auto;
    border: 1px solid var(--border);
    border-radius: 10px;
    background: var(--surface);
}}
table.tbl {{ width: 100%; border-collapse: collapse; font-size: 0.88rem; }}
table.tbl th {{
    text-align: left;
    padding: 0.65rem 0.9rem;
    color: var(--muted);
    font-weight: 600;
    border-bottom: 1px solid var(--border);
    white-space: nowrap;
}}
table.tbl td {{
    padding: 0.6rem 0.9rem;
    color: var(--text);
    border-bottom: 1px solid var(--border);
    vertical-align: top;
}}
table.tbl tr:last-child td {{ border-bottom: none; }}

footer {{ visibility: hidden; }}

@media (max-width: 760px) {{
    .stats {{ grid-template-columns: repeat(2, 1fr); }}
    .sev-row {{ grid-template-columns: repeat(2, 1fr); }}
    .wordmark {{ font-size: 2rem; }}
}}
</style>
""",
    unsafe_allow_html=True,
)


# ---------------------------------
# HELPERS
# ---------------------------------

def html(markup: str) -> None:
    """Render HTML without Markdown treating indented lines as code."""
    flat = "".join(line.strip() for line in markup.splitlines())
    st.markdown(flat, unsafe_allow_html=True)


def render_table(df: pd.DataFrame) -> None:
    """Render a DataFrame as a themed HTML table (cell text is HTML-escaped)."""
    table = df.to_html(index=False, classes="tbl", border=0, escape=True)
    st.markdown(f'<div class="tbl-wrap">{table}</div>', unsafe_allow_html=True)


def compute_score(analysis, security, optimization) -> int:
    score = 100
    score -= min(len(analysis["issues"]) * 3, 30)
    score -= min(
        security["high"] * 15 + security["medium"] * 7 + security["low"] * 3,
        50,
    )
    score -= min(optimization["total_suggestions"] * 2, 20)
    return max(score, 0)


def verdict_for(score: int):
    if score >= 85:
        return "Looking healthy", ACCENT, "Few or no problems found. Review any remaining items below."
    if score >= 60:
        return "Needs attention", MEDIUM, "Some issues are worth fixing before this code is shared or deployed."
    return "At risk", HIGH, "Serious issues were found. Start with the security findings."


# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:
    st.markdown("### CodeGuardian")
    st.caption("Static analysis for Python")

    st.markdown("**Checks that run**")
    st.markdown(
        "- Syntax and structure (AST)\n"
        "- Code quality (Pylint)\n"
        "- Security (Bandit)\n"
        "- Performance and style hints"
    )

    st.divider()

    st.markdown("**Score guide**")
    st.markdown(
        f"<span style='color:{ACCENT}'>85–100</span> healthy<br>"
        f"<span style='color:{MEDIUM}'>60–84</span> needs attention<br>"
        f"<span style='color:{HIGH}'>0–59</span> at risk",
        unsafe_allow_html=True,
    )


# ---------------------------------
# HEADER
# ---------------------------------

html(
    """
<h1 class="wordmark">Code<span>Guardian</span></h1>
<p class="tagline">Paste Python code to check its quality, find security
problems and get suggestions to make it faster.</p>
"""
)


# ---------------------------------
# CODE INPUT
# ---------------------------------

sample_code = """import os

def calculate(numbers):

    result = []

    for i in range(len(numbers)):
        print(numbers[i])
        result.append(numbers[i] * 2)

    return result


class Calculator:
    pass
"""

html('<p class="section-title">Your code</p>')

uploaded = st.file_uploader(
    "Upload a .py file (optional)",
    type=["py"],
    label_visibility="visible",
)

default_code = uploaded.getvalue().decode("utf-8", errors="replace") if uploaded else sample_code

code = st.text_area(
    "Python code",
    value=default_code,
    height=300,
    placeholder="Paste Python code here",
    label_visibility="collapsed",
    key=f"editor_{uploaded.name if uploaded else 'sample'}",
)

# ---------------------------------
# ANALYSIS BUTTON
# ---------------------------------

if st.button("Analyze code", type="primary", use_container_width=True):

    if not code.strip():
        st.warning("Add some Python code first, then select Analyze code.")

    else:
        with st.spinner("Checking syntax, quality and security…"):

            analysis = analyze_code(code)

            if not analysis["syntax_valid"]:
                st.error(
                    "This code has a syntax error, so it can't be analyzed. "
                    "Fix the lines below and try again."
                )
                st.json(analysis["issues"])
                st.session_state.pop("analysis", None)

            else:
                st.session_state["analysis"] = analysis
                st.session_state["security"] = scan_security(code)
                st.session_state["optimization"] = optimize_code(code)
                st.session_state["analyzed_code"] = code


# ---------------------------------
# DISPLAY RESULTS
# ---------------------------------

if "analysis" not in st.session_state:

    html(
        """
<div class="empty">Results appear here after you analyze your code.</div>
"""
    )

else:

    analysis = st.session_state["analysis"]
    security = st.session_state["security"]
    optimization = st.session_state["optimization"]

    score = compute_score(analysis, security, optimization)
    label, color, blurb = verdict_for(score)

    html(
        f"""
<div class="summary">
  <div class="score-ring" style="--p:{score};--c:{color}"><span>{score}</span></div>
  <div class="verdict">
    <h3 style="color:{color}">{label}</h3>
    <p>{blurb}</p>
  </div>
  <div class="stats">
    <div class="stat"><b>{analysis["lines_of_code"]}</b><small>Lines of code</small></div>
    <div class="stat"><b>{analysis["functions"]}</b><small>Functions</small></div>
    <div class="stat"><b>{len(analysis["issues"])}</b><small>Quality issues</small></div>
    <div class="stat"><b>{security["total_issues"]}</b><small>Security issues</small></div>
    <div class="stat"><b>{optimization["total_suggestions"]}</b><small>Suggestions</small></div>
  </div>
</div>
"""
    )

    tab_quality, tab_security, tab_opt, tab_report = st.tabs(
        [
            f"Quality ({len(analysis['issues'])})",
            f"Security ({security['total_issues']})",
            f"Optimization ({optimization['total_suggestions']})",
            "Report",
        ]
    )

    # ---- QUALITY ----
    with tab_quality:

        st.success("Syntax is valid.")

        if analysis["issues"]:
            render_table(pd.DataFrame(analysis["issues"]))
        else:
            st.success("Pylint found no issues.")

    # ---- SECURITY ----
    with tab_security:

        html(
            f"""
<div class="sev-row">
  <div class="sev" style="--c:{ACCENT}"><b>{security["total_issues"]}</b><small>Total</small></div>
  <div class="sev" style="--c:{HIGH}"><b>{security["high"]}</b><small>High</small></div>
  <div class="sev" style="--c:{MEDIUM}"><b>{security["medium"]}</b><small>Medium</small></div>
  <div class="sev" style="--c:{LOW}"><b>{security["low"]}</b><small>Low</small></div>
</div>
"""
        )

        if security["issues"]:

            left, right = st.columns([3, 2], gap="large")

            with left:
                render_table(pd.DataFrame(security["issues"]))

            with right:
                fig = go.Figure(
                    go.Pie(
                        labels=["High", "Medium", "Low"],
                        values=[
                            security["high"],
                            security["medium"],
                            security["low"],
                        ],
                        hole=0.62,
                        marker=dict(
                            colors=[HIGH, MEDIUM, LOW],
                            line=dict(color=BG, width=3),
                        ),
                        textinfo="value",
                        sort=False,
                    )
                )
                fig.update_layout(
                    title=dict(text="Issues by severity", font=dict(size=14, color=TEXT)),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color=TEXT, family="Instrument Sans"),
                    legend=dict(orientation="h", y=-0.1),
                    margin=dict(t=50, b=10, l=10, r=10),
                    height=320,
                )
                st.plotly_chart(fig, use_container_width=True)

        else:
            st.success("Bandit found no security problems.")

    # ---- OPTIMIZATION ----
    with tab_opt:

        if optimization["suggestions"]:

            for item in optimization["suggestions"]:

                with st.expander(f"{item['category']} · line {item['line']}"):
                    st.markdown(f"**Issue:** {item['issue']}")
                    st.info(item["suggestion"])

        else:
            st.success("No optimization suggestions. Nice work.")

    # ---- REPORT ----
    with tab_report:

        report = {
            "project": "CodeGuardian-AI",
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "score": score,
            "analysis": analysis,
            "security": security,
            "optimization": optimization,
        }

        report_json = json.dumps(report, indent=4)

        st.markdown(
            "Save the full results, including every issue and suggestion, as a JSON file."
        )

        st.download_button(
            label="Download JSON report",
            data=report_json,
            file_name=f"codeguardian_report_{datetime.now():%Y%m%d_%H%M}.json",
            mime="application/json",
            use_container_width=True,
        )

        with st.expander("Preview report"):
            st.code(report_json, language="json")

        with st.expander("Analyzed code"):
            st.code(st.session_state["analyzed_code"], language="python")