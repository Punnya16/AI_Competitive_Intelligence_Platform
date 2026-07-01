# ==========================================================
# TAB 2 : Market Analytics Dashboard
# ==========================================================
# Performs automatic analytics on all stored documents.
#
# Includes:
#
# • Sentiment Analysis
# • Topic Extraction
# • Source Distribution
# • Competitor Mention Analysis
# • Interactive Charts
#
# Provides high-level business insights from collected
# market intelligence.
# ==========================================================

import streamlit as st
import pandas as pd
import plotly.express as px

from analysis.sentiment import analyze_sentiment
from analysis.topics import extract_topics
from analysis.competitors import count_mentions

def render_analytics_tab(df):
    
    # Market Analytics
    st.header(
        "Market Analytics"
    )

    analysis_df = df.copy()

    sentiments = []

    for content in analysis_df["Content"]:

        sentiment = analyze_sentiment(
            str(content)
        )

        sentiments.append(
            sentiment
        )

    analysis_df[
        "sentiment"
    ] = sentiments


    # Sentiment table
    st.subheader(
        "Sentiment Results"
    )

    st.dataframe(

        analysis_df[
            [
                "Source Name",
                "sentiment"
            ]
        ]
    )



    # Sentiment Pie Chart

    sentiment_summary = (
        analysis_df["sentiment"]
        .value_counts()
        .reset_index()
    )

    sentiment_summary.columns = [
        "sentiment",
        "count"
    ]

    fig = px.pie(

        sentiment_summary,

        names="sentiment",

        values="count",

        title="Sentiment Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )



    # Source Distribution

    source_summary = (
        analysis_df["Source Type"]
        .value_counts()
        .reset_index()
    )

    source_summary.columns = [
        "Source Type",
        "count"
    ]

    fig = px.bar(

        source_summary,

        x="Source Type",

        y="count",

        title="Data Sources"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )



    # Topic Extraction - extract topics from content

    all_text = list(
        analysis_df["Content"]
    )

    topics = []

    if len(all_text) > 0:

        topics = extract_topics(
            all_text,
            15
        )

    st.subheader(
        "Top Topics"
    )

    st.write(
        topics
    )



    # Competitor Detection Input

    competitors = st.text_area(
    """
    Competitors
    """
    )

    competitor_list = [

        c.strip()

        for c in competitors.splitlines()

        if c.strip()
    ]


    # counting mentions

    mention_results = {}

    for competitor in competitor_list:

        mention_results[
            competitor
        ] = 0


    for content in all_text:

        counts = count_mentions(

            str(content),

            competitor_list
        )

        for company in counts:

            mention_results[
                company
            ] += counts[
                company
            ]


    mentions_df = pd.DataFrame(

        mention_results.items(),

        columns=[
            "Company",
            "Mentions"
        ]
    )


    # Displaying and Chart

    st.subheader(
        "Competitor Mentions"
    )

    st.dataframe(
        mentions_df
    )

    if not mentions_df.empty:

        fig = px.bar(

            mentions_df,

            x="Company",

            y="Mentions",

            title="Competitor Visibility"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # Top of analysis section

    col1, col2, col3 = st.columns(3)

    col1.metric(

        "Documents",

        len(analysis_df)
    )

    col2.metric(

        "Topics",

        len(topics)
    )

    col3.metric(

        "Competitors",

        len(competitor_list)
    )