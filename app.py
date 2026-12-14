"""
==========================================================
AI Competitive Intelligence Platform

Main Application

Responsibilities

• Configure Streamlit
• Load global CSS
• Initialize database
• Load shared document data
• Render the platform header, sidebar and workspaces
• Render each UI module

Business logic is implemented inside the ui/ folder.

# ==========================================================
# Technologies Used
#
# Frontend      : Streamlit
# Database      : SQLite
# Vector Store  : ChromaDB
# Embeddings    : Sentence Transformers
# Framework     : LangChain
# LLM           : Google Gemini
# Visualizations: Plotly
# ==========================================================
==========================================================
"""

import os
from datetime import datetime, timezone

import pandas as pd
import streamlit as st

from database.db import (
    create_tables,
    get_all_documents,
)

from ui.components import (
    html,
    safe,
    corpus_summary,
    SOURCE_LABELS,
)

from ui.upload_tab import render_upload_tab
from ui.analytics_tab import render_analytics_tab
from ui.assistant_tab import render_assistant_tab
from ui.report_tab import render_report_tab
from ui.document_tab import render_document_tab


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==========================================================
# Streamlit Page Configuration
# Must be the FIRST Streamlit command
# ==========================================================

st.set_page_config(
    page_title="Competitive Intelligence Platform",
    page_icon="◎",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================================
# Create SQLite tables if they do not exist
# ==========================================================

create_tables()

# ==========================================================
# Load Global CSS
# ==========================================================

with open(os.path.join(BASE_DIR, "ui", "style.css")) as css:
    html(f"<style>{css.read()}</style>")

# ==========================================================
# Load Documents (once, shared by every workspace)
# ==========================================================

COLUMNS = ["ID", "Source Type", "Source Name", "Content", "Created"]

documents = get_all_documents()
df = pd.DataFrame(documents, columns=COLUMNS) if documents else pd.DataFrame(columns=COLUMNS)

summary = corpus_summary(df)


def gemini_key_configured():
    try:
        if st.secrets.get("GOOGLE_API_KEY"):
            return True
    except Exception:
        pass
    return bool(os.getenv("GOOGLE_API_KEY"))


def relative_time(ts):
    if ts is None or pd.isna(ts):
        return "No ingests yet"
    # SQLite CURRENT_TIMESTAMP is stored in UTC
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    delta = now - ts.to_pydatetime().replace(tzinfo=None)
    seconds = max(int(delta.total_seconds()), 0)
    if seconds < 60:
        return "Updated just now"
    if seconds < 3600:
        return f"Updated {seconds // 60} min ago"
    if seconds < 86400:
        return f"Updated {seconds // 3600} h ago"
    return f"Updated {ts.strftime('%d %b %Y')}"


# ==========================================================
# Header: identity, status and corpus composition
# ==========================================================

BRAND_MARK = """
<svg class="ci-mark" viewBox="0 0 40 40" aria-hidden="true">
  <circle cx="20" cy="20" r="17" fill="none" stroke="#6E9BFF" stroke-width="1.5" opacity=".45"/>
  <circle cx="20" cy="20" r="10.5" fill="none" stroke="#6E9BFF" stroke-width="1.5" opacity=".75"/>
  <path d="M20 20 L33 11" stroke="#D4A64A" stroke-width="2" stroke-linecap="round"/>
  <circle cx="20" cy="20" r="3" fill="#E4EAF2"/>
  <circle cx="29.5" cy="13.6" r="2.2" fill="#D4A64A"/>
</svg>
"""

key_ok = gemini_key_configured()
tracked = st.session_state.get("company_name", "").strip()

status_pills = (
    f'<span class="ci-pill {"ci-pill-ok" if key_ok else "ci-pill-warn"}">'
    f'<i></i>{"Gemini connected" if key_ok else "Gemini key missing"}</span>'
)

total = summary["total"]
segments, legend = "", ""
for key in ("PDF", "URL", "NEWS"):
    count = summary["by_type"][key]
    share = (count / total * 100) if total else 0
    if count:
        segments += (
            f'<span class="ci-ribbon-seg ci-seg-{key.lower()}" '
            f'style="flex:{share:.2f}" title="{SOURCE_LABELS[key]}: {count}"></span>'
        )
    legend += (
        f'<span class="ci-legend-item"><i class="ci-dot ci-seg-{key.lower()}"></i>'
        f'{SOURCE_LABELS[key]}<b>{count}</b></span>'
    )

ribbon = (
    f'<div class="ci-ribbon">{segments}</div>'
    if total else
    '<div class="ci-ribbon ci-ribbon-empty"><span>Add reports, web pages or news to build the corpus</span></div>'
)

tracking_line = (
    f'Tracking <b>{safe(tracked)}</b>' if tracked
    else 'No company selected'
)

html(f"""
<header class="ci-header">
  <div class="ci-header-top">
    <div class="ci-brand">
      {BRAND_MARK}
      <div>
        <div class="ci-brand-name">Competitive Intelligence</div>
        <div class="ci-brand-sub">{tracking_line}</div>
      </div>
    </div>
    <div class="ci-status">{status_pills}</div>
  </div>
  <div class="ci-corpus">
    <div class="ci-corpus-count">
      <span class="ci-corpus-num">{total}</span>
      <span class="ci-corpus-label">{"source" if total == 1 else "sources"} in corpus<br>
        <em>{relative_time(summary["last_ingest"])}</em></span>
    </div>
    <div class="ci-corpus-bar">
      {ribbon}
      <div class="ci-legend">{legend}</div>
    </div>
  </div>
</header>
""")

# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:
    html(f"""
    <div class="ci-side-brand">{BRAND_MARK}<span>CI Platform</span></div>
    <div class="ci-side-group">
      <div class="ci-side-heading">Corpus</div>
      <div class="ci-side-row"><span>Reports</span><b>{summary["by_type"]["PDF"]}</b></div>
      <div class="ci-side-row"><span>Web pages</span><b>{summary["by_type"]["URL"]}</b></div>
      <div class="ci-side-row"><span>News articles</span><b>{summary["by_type"]["NEWS"]}</b></div>
      <div class="ci-side-row ci-side-total"><span>Total</span><b>{total}</b></div>
    </div>
    <div class="ci-side-group">
      <div class="ci-side-heading">Pipeline</div>
      <div class="ci-side-row"><span>Language model</span><b>Gemini 2.5 Flash</b></div>
      <div class="ci-side-row"><span>Embeddings</span><b>MiniLM-L6-v2</b></div>
      <div class="ci-side-row"><span>Vector store</span><b>ChromaDB</b></div>
      <div class="ci-side-row"><span>Retrieval</span><b>Top 10 chunks</b></div>
    </div>
    <p class="ci-side-note">Answers and reports are grounded only in the sources you add.
    Remove a source from the Library to drop it from retrieval.</p>
    """)

# ==========================================================
# Workspaces
# ==========================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Ingest",
        "Analytics",
        "Ask the analyst",
        "Briefing report",
        "Library",
    ]
)

with tab1:
    company_name = render_upload_tab()

with tab2:
    render_analytics_tab(df)

with tab3:
    render_assistant_tab(has_documents=not df.empty)

with tab4:
    render_report_tab(company_name, has_documents=not df.empty)

with tab5:
    render_document_tab(df)
