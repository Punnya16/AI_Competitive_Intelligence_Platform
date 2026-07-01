"""
==========================================================
AI Competitive Intelligence Platform

Main Application

Responsibilities

• Configure Streamlit
• Load global CSS
• Initialize database
• Load shared document data
• Create dashboard tabs
• Render each UI module

Business logic is implemented inside the ui/ folder.

# ==========================================================
# AI Competitive Intelligence Platform
# ==========================================================
#
# Technologies Used
#
# Frontend      : Streamlit
# Database      : SQLite
# Vector Store  : ChromaDB
# Embeddings    : Sentence Transformers
# Framework     : LangChain
# LLM           : Google Gemini
# Visualizations: Plotly
#
# Features
#
# • PDF, URL and News ingestion
# • Semantic Search (RAG)
# • AI Question Answering
# • Market Analytics
# • Competitor Analysis
# • AI Report Generation
# • PDF Export
# • Document Management
#
# ==========================================================

==========================================================
"""

import streamlit as st
import pandas as pd

from database.db import (
    create_tables,
    get_all_documents,
    document_count
)

from ui.upload_tab import (
    render_upload_tab
)

from ui.analytics_tab import (
    render_analytics_tab
)

from ui.assistant_tab import (
    render_assistant_tab
)

from ui.report_tab import (
    render_report_tab
)

from ui.document_tab import (
    render_document_tab
)

# ==========================================================
# Streamlit Page Configuration
# Must be the FIRST Streamlit command
# ==========================================================

st.set_page_config(

    page_title="AI Competitive Intelligence",

    layout="wide"

)

# ==========================================================
# Create SQLite tables if they do not exist
# ==========================================================

create_tables()

# ==========================================================
# Load Global CSS
# ==========================================================

with open("ui/style.css") as css:

    st.markdown(

        f"<style>{css.read()}</style>",

        unsafe_allow_html=True

    )

# ==========================================================
# Dashboard Title
# ==========================================================

st.title(
    "📊 AI Competitive Intelligence Platform"
)

st.caption(
    "Analyze reports • Track competitors • Discover trends • Chat with your market data"
)

# ==========================================================
# Sidebar
# ==========================================================

st.sidebar.title(
    "Market Intelligence"
)

st.sidebar.metric(

    "Documents Stored",

    document_count()

)

# ==========================================================
# Load Documents
#
# Documents are loaded ONCE and shared across
# Analytics, AI Assistant, AI Report and
# Document Management.
# ==========================================================


documents = get_all_documents()

if documents:

    df = pd.DataFrame(

        documents,

        columns=[

            "ID",

            "Source Type",

            "Source Name",

            "Content",

            "Created"

        ]

    )

else:

    df = pd.DataFrame(

        columns=[

            "ID",

            "Source Type",

            "Source Name",

            "Content",

            "Created"

        ]

    )

# ==========================================================
# Dashboard Navigation Tabs
# ==========================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs(

    [

        "📥 Upload",

        "📊 Analytics",

        "🤖 AI Assistant",

        "📄 AI Report",

        "📁 Document Management"

    ]

)

# ==========================================================
# TAB 1 : Upload & Data Collection
# ==========================================================

with tab1:

    company_name = render_upload_tab()

# ==========================================================
# TAB 2 : Analytics Dashboard
# ==========================================================

with tab2:

    if df.empty:

        st.info(
            "No documents available for analysis."
        )

    else:

        render_analytics_tab(df)

# ==========================================================
# TAB 3 : AI Assistant (RAG)
# ==========================================================

with tab3:

    render_assistant_tab()

# ==========================================================
# TAB 4 : AI Report Generator
# ==========================================================

with tab4:

    render_report_tab(company_name)

# ==========================================================
# TAB 5 : Document Management
# ==========================================================

with tab5:

    render_document_tab(df)