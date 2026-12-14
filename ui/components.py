"""
==========================================================
Shared UI building blocks
==========================================================

Small helpers used by every tab so the platform keeps one
visual language:

• Palette constants (mirrors .streamlit/config.toml)
• Section headers and panels
• Status pills and source badges
• A Plotly layout that matches the app theme
• Cached sentiment scoring shared by header + analytics
==========================================================
"""

from html import escape

import pandas as pd
import streamlit as st

from analysis.sentiment import analyze_sentiment


# ----------------------------------------------------------
# Palette
# ----------------------------------------------------------

INK = "#0C1421"
DECK = "#121C2C"
RULE = "#22314A"
PAPER = "#E4EAF2"
FOG = "#8494AD"
SIGNAL = "#6E9BFF"
BRASS = "#D4A64A"

SENTIMENT_COLORS = {
    "POSITIVE": "#46B98C",
    "NEUTRAL": "#7F8EA6",
    "NEGATIVE": "#E06A5F",
    "UNKNOWN": "#4A5A73",
}

SOURCE_COLORS = {
    "PDF": SIGNAL,
    "URL": "#4FC3D9",
    "NEWS": BRASS,
}

SOURCE_LABELS = {
    "PDF": "Reports",
    "URL": "Web pages",
    "NEWS": "News",
}


# ----------------------------------------------------------
# Text helpers
# ----------------------------------------------------------

def html(markup):
    """Render trusted markup built by these helpers.

    Lines are stripped and blank lines dropped so indented HTML
    is not treated as a Markdown code block and HTML blocks
    are not split.
    """
    flat = "\n".join(
        line.strip() for line in str(markup).splitlines() if line.strip()
    )
    st.markdown(flat, unsafe_allow_html=True)


def safe(text):
    """Escape user / document text before it goes into HTML."""
    return escape(str(text)) if text is not None else ""


def section_header(title, description=None):
    """Consistent title + one-line description for each tab."""
    desc = (
        f'<p class="ci-section-desc">{safe(description)}</p>'
        if description else ""
    )
    html(
        f'<div class="ci-section"><h2 class="ci-section-title">'
        f'{safe(title)}</h2>{desc}</div>'
    )


def panel_title(title, hint=None):
    hint_html = (
        f'<span class="ci-panel-hint">{safe(hint)}</span>'
        if hint else ""
    )
    html(
        f'<div class="ci-panel-title"><span>{safe(title)}</span>'
        f'{hint_html}</div>'
    )


def source_badge(source_type):
    key = str(source_type).upper()
    label = SOURCE_LABELS.get(key, key.title())
    return f'<span class="ci-badge ci-badge-{key.lower()}">{safe(label)}</span>'


def empty_state(title, body):
    html(
        f'<div class="ci-empty"><div class="ci-empty-mark"></div>'
        f'<h4>{safe(title)}</h4><p>{safe(body)}</p></div>'
    )


def stat_block(label, value, note=None, tone=None):
    tone_cls = f" ci-stat-{tone}" if tone else ""
    note_html = f'<div class="ci-stat-note">{safe(note)}</div>' if note else ""
    return (
        f'<div class="ci-stat{tone_cls}">'
        f'<div class="ci-stat-label">{safe(label)}</div>'
        f'<div class="ci-stat-value">{safe(value)}</div>'
        f'{note_html}</div>'
    )


# ----------------------------------------------------------
# Plotly theme
# ----------------------------------------------------------

def style_figure(fig, height=320, legend=True):
    """Apply the platform's chart styling to a Plotly figure."""
    fig.update_layout(
        height=height,
        margin=dict(l=8, r=8, t=8, b=8),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="IBM Plex Sans, sans-serif", color=FOG, size=12),
        showlegend=legend,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            font=dict(color=PAPER, size=12),
            bgcolor="rgba(0,0,0,0)",
            title=dict(text=""),
        ),
        hoverlabel=dict(
            bgcolor=DECK,
            bordercolor=RULE,
            font=dict(family="IBM Plex Sans, sans-serif", color=PAPER),
        ),
        bargap=0.35,
    )
    fig.update_xaxes(
        gridcolor=RULE, zerolinecolor=RULE, linecolor=RULE,
        tickfont=dict(color=FOG), title_font=dict(color=FOG),
    )
    fig.update_yaxes(
        gridcolor=RULE, zerolinecolor=RULE, linecolor=RULE,
        tickfont=dict(color=FOG), title_font=dict(color=FOG),
    )
    return fig


CHART_CONFIG = {"displayModeBar": False}


# ----------------------------------------------------------
# Shared analysis (cached)
# ----------------------------------------------------------

@st.cache_data(show_spinner=False)
def _score_texts(texts):
    return [analyze_sentiment(str(t)) for t in texts]


def with_sentiment(df):
    """Return a copy of df with a cached `sentiment` column."""
    out = df.copy()
    if out.empty:
        out["sentiment"] = []
        return out
    out["sentiment"] = _score_texts(tuple(out["Content"].astype(str)))
    return out


def corpus_summary(df):
    """Counts used by the header and sidebar."""
    counts = (
        df["Source Type"].astype(str).str.upper().value_counts().to_dict()
        if not df.empty else {}
    )
    last = None
    if not df.empty:
        created = pd.to_datetime(df["Created"], errors="coerce")
        if created.notna().any():
            last = created.max()
    return {
        "total": len(df),
        "by_type": {k: counts.get(k, 0) for k in ("PDF", "URL", "NEWS")},
        "last_ingest": last,
    }
