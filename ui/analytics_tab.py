# ==========================================================
# TAB 2 : Market Analytics Dashboard
# ==========================================================
# Performs automatic analytics on all stored documents.
#
# Includes:
#
# • Headline indicators
# • Sentiment Analysis (overall and by source type)
# • Topic Extraction with term frequency
# • Competitor Mention Analysis
# • Per-source sentiment table
# ==========================================================

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer

from analysis.topics import extract_topics
from analysis.competitors import count_mentions

from ui.components import (
    html,
    section_header,
    panel_title,
    empty_state,
    stat_block,
    style_figure,
    with_sentiment,
    CHART_CONFIG,
    SENTIMENT_COLORS,
    SOURCE_LABELS,
    SIGNAL,
    BRASS,
    PAPER,
)


SENTIMENT_ORDER = ["POSITIVE", "NEUTRAL", "NEGATIVE"]


@st.cache_data(show_spinner=False)
def _topic_frequencies(texts, n_topics=15):
    topics = extract_topics(list(texts), n_topics)
    if not topics:
        return pd.DataFrame(columns=["Topic", "Mentions"])
    vec = CountVectorizer(vocabulary=topics)
    counts = vec.transform([str(t).lower() for t in texts]).sum(axis=0).A1
    out = pd.DataFrame({"Topic": topics, "Mentions": counts})
    return out.sort_values("Mentions", ascending=True)


def render_analytics_tab(df):

    section_header(
        "Market analytics",
        "Sentiment, recurring themes and competitor visibility across every source in the corpus.",
    )

    if df.empty:
        empty_state(
            "Nothing to analyse yet",
            "Ingest a report, web page or news feed and the analytics will build automatically.",
        )
        return

    analysis_df = with_sentiment(df)
    texts = tuple(analysis_df["Content"].astype(str))
    total = len(analysis_df)

    counts = analysis_df["sentiment"].value_counts()
    pos = int(counts.get("POSITIVE", 0))
    neg = int(counts.get("NEGATIVE", 0))
    neu = int(counts.get("NEUTRAL", 0))
    net = (pos - neg) / total * 100 if total else 0

    topic_df = _topic_frequencies(texts)

    # ------------------------------------------------------
    # Headline indicators
    # ------------------------------------------------------

    html(
        '<div class="ci-stats">'
        + stat_block("Sources analysed", f"{total}")
        + stat_block(
            "Positive coverage",
            f"{pos / total * 100:.0f}%",
            f"{pos} of {total} sources",
            "pos",
        )
        + stat_block(
            "Net sentiment",
            f"{net:+.0f}",
            "Positive share minus negative share",
            "pos" if net > 0 else ("neg" if net < 0 else None),
        )
        + stat_block(
            "Negative coverage",
            f"{neg / total * 100:.0f}%",
            f"{neg} of {total} sources",
            "neg",
        )
        + "</div>"
    )

    # ------------------------------------------------------
    # Sentiment
    # ------------------------------------------------------

    left, right = st.columns([1, 1.5], gap="medium")

    with left:
        with st.container(border=True):
            panel_title("Sentiment distribution")

            summary = pd.DataFrame(
                {"sentiment": SENTIMENT_ORDER, "count": [pos, neu, neg]}
            )
            summary = summary[summary["count"] > 0]

            fig = go.Figure(
                go.Pie(
                    labels=[s.title() for s in summary["sentiment"]],
                    values=summary["count"],
                    hole=0.68,
                    sort=False,
                    marker=dict(
                        colors=[SENTIMENT_COLORS[s] for s in summary["sentiment"]],
                        line=dict(color="#121C2C", width=3),
                    ),
                    textinfo="none",
                    hovertemplate="%{label}: %{value} sources (%{percent})<extra></extra>",
                )
            )
            fig.add_annotation(
                text=f"<b>{net:+.0f}</b><br><span style='font-size:12px'>net score</span>",
                showarrow=False,
                font=dict(size=26, color=PAPER, family="IBM Plex Sans Condensed"),
            )
            st.plotly_chart(style_figure(fig, height=300), width="stretch", config=CHART_CONFIG)

    with right:
        with st.container(border=True):
            panel_title("Sentiment by source type", "Share of sources in each type")

            by_type = (
                analysis_df.assign(
                    Type=analysis_df["Source Type"].astype(str).str.upper().map(
                        lambda t: SOURCE_LABELS.get(t, t.title())
                    )
                )
                .groupby(["Type", "sentiment"])
                .size()
                .reset_index(name="count")
            )
            by_type["share"] = by_type["count"] / by_type.groupby("Type")["count"].transform("sum") * 100
            by_type["Sentiment"] = by_type["sentiment"].str.title()

            fig = px.bar(
                by_type,
                y="Type",
                x="share",
                color="Sentiment",
                orientation="h",
                custom_data=["count"],
                category_orders={"Sentiment": [s.title() for s in SENTIMENT_ORDER]},
                color_discrete_map={s.title(): c for s, c in SENTIMENT_COLORS.items()},
            )
            fig.update_traces(
                hovertemplate="%{y}, %{fullData.name}: %{customdata[0]} sources (%{x:.0f}%)<extra></extra>",
                marker_line_width=0,
            )
            fig.update_layout(barmode="stack", xaxis_title=None, yaxis_title=None, legend_title_text="")
            fig.update_xaxes(range=[0, 100], ticksuffix="%")
            st.plotly_chart(style_figure(fig, height=300), width="stretch", config=CHART_CONFIG)

    # ------------------------------------------------------
    # Topics + competitors
    # ------------------------------------------------------

    left, right = st.columns([1.15, 1], gap="medium")

    with left:
        with st.container(border=True):
            panel_title("Recurring themes", "Most frequent terms across the corpus")

            if topic_df.empty:
                st.caption("Not enough text to extract themes yet.")
            else:
                fig = px.bar(topic_df, x="Mentions", y="Topic", orientation="h")
                fig.update_traces(
                    marker_color=SIGNAL,
                    marker_line_width=0,
                    hovertemplate="%{y}: %{x} mentions<extra></extra>",
                )
                fig.update_layout(xaxis_title=None, yaxis_title=None)
                st.plotly_chart(
                    style_figure(fig, height=max(260, 24 * len(topic_df) + 40), legend=False),
                    width="stretch",
                    config=CHART_CONFIG,
                )

    with right:
        with st.container(border=True):
            panel_title("Competitor visibility", "Mentions across all sources")

            competitors = st.text_area(
                "Competitors to track",
                key="competitors",
                placeholder="One company per line\nRivian\nBYD\nFord",
                height=110,
            )

            competitor_list = [c.strip() for c in competitors.splitlines() if c.strip()]

            if not competitor_list:
                st.caption("Add competitor names to compare how often each appears in your sources.")
            else:
                mention_results = {c: 0 for c in competitor_list}
                source_hits = {c: 0 for c in competitor_list}

                for content in texts:
                    found = count_mentions(str(content), competitor_list)
                    for company, n in found.items():
                        mention_results[company] += n
                        if n:
                            source_hits[company] += 1

                mentions_df = pd.DataFrame(
                    {
                        "Company": list(mention_results.keys()),
                        "Mentions": list(mention_results.values()),
                        "Sources": [source_hits[c] for c in mention_results],
                    }
                ).sort_values("Mentions", ascending=True)

                fig = px.bar(mentions_df, x="Mentions", y="Company", orientation="h", custom_data=["Sources"])
                fig.update_traces(
                    marker_color=BRASS,
                    marker_line_width=0,
                    hovertemplate="%{y}: %{x} mentions in %{customdata[0]} sources<extra></extra>",
                )
                fig.update_layout(xaxis_title=None, yaxis_title=None)
                st.plotly_chart(
                    style_figure(fig, height=max(180, 38 * len(mentions_df) + 40), legend=False),
                    width="stretch",
                    config=CHART_CONFIG,
                )

    # ------------------------------------------------------
    # Source-level detail
    # ------------------------------------------------------

    with st.container(border=True):
        panel_title("Source-level sentiment", f"{total} sources")

        table = analysis_df[["Source Type", "Source Name", "sentiment", "Created"]].copy()
        table["Source Type"] = table["Source Type"].astype(str).str.upper().map(
            lambda t: SOURCE_LABELS.get(t, t.title())
        )
        table["sentiment"] = table["sentiment"].str.title()
        table["Created"] = pd.to_datetime(table["Created"], errors="coerce")

        st.dataframe(
            table,
            hide_index=True,
            width="stretch",
            column_config={
                "Source Type": st.column_config.TextColumn("Type", width="small"),
                "Source Name": st.column_config.TextColumn("Source", width="large"),
                "sentiment": st.column_config.TextColumn("Sentiment", width="small"),
                "Created": st.column_config.DatetimeColumn("Added", format="D MMM YYYY, HH:mm"),
            },
        )
