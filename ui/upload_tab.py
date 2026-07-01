"""
TAB 1 : Upload & Data Collection

Allows users to upload:

• PDF Reports
• Website URLs
• Company News

Workflow

Upload
    ↓
Extract Text
    ↓
Store in SQLite
    ↓
Chunk Documents
    ↓
Generate Embeddings
    ↓
Store in ChromaDB

Once completed, the application reruns so that
all tabs automatically display the latest data.
"""

import os

import streamlit as st

from utils.pdf_reader import (
    extract_pdf_text
)

from utils.url_reader import (
    extract_article
)

from utils.news_collector import (
    collect_news
)

from utils.text_chunker import (
    chunk_text
)

from database.db import (
    insert_document
)

from vectorstore.chroma_manager import (
    add_documents
)


def render_upload_tab():

    st.header("📥 Upload Market Intelligence")

    # -----------------------------------------------------
    # Show success message after rerun
    # -----------------------------------------------------

    if st.session_state.get("upload_success", False):

        st.success(
            "✅ Documents processed and indexed successfully."
        )

        del st.session_state["upload_success"]

    # -----------------------------------------------------
    # Company Name
    # -----------------------------------------------------

    company_name = st.text_input(
        "Company Name"
    )

    # -----------------------------------------------------
    # PDF Upload
    # -----------------------------------------------------

    pdf_files = st.file_uploader(

        "Upload PDF Reports",

        type=["pdf"],

        accept_multiple_files=True

    )

    # -----------------------------------------------------
    # URL Upload
    # -----------------------------------------------------

    url_text = st.text_area(

        "Paste URLs (one per line)"

    )

   

    # ----------------------------------------------------------
    # Analyze Button
    # ----------------------------------------------------------
    # Processes uploaded data by:
    #
    # 1. Extracting text
    # 2. Saving to SQLite
    # 3. Splitting into chunks
    # 4. Creating embeddings
    # 5. Storing vectors in ChromaDB
    #
    # Once completed, documents become searchable by the AI.
    # ----------------------------------------------------------

    if st.button(

        "Analyze",

        key="analyze"

    ):

        processed = False

        # =================================================
        # PDF Processing
        # =================================================

        if pdf_files:

            for pdf in pdf_files:

                filepath = os.path.join(

                    "uploads",

                    pdf.name

                )

                with open(

                    filepath,

                    "wb"

                ) as f:

                    f.write(

                        pdf.read()

                    )

                text = extract_pdf_text(

                    filepath

                )

                if text:

                    doc_id = insert_document(

                        source_type="PDF",

                        source_name=pdf.name,

                        content=text

                    )

                    chunks = chunk_text(text)

                    add_documents(

                        doc_id=doc_id,

                        chunks=chunks,

                        source_name=pdf.name,

                        source_type="PDF"

                    )

                    processed = True

        # =================================================
        # URL Processing
        # =================================================

        if url_text:

            urls = [

                url.strip()

                for url in url_text.splitlines()

                if url.strip()

            ]

            for url in urls:

                article_text = extract_article(

                    url

                )

                if article_text:

                    doc_id = insert_document(

                        "URL",

                        url,

                        article_text

                    )

                    chunks = chunk_text(article_text)

                    add_documents(

                        doc_id=doc_id,

                        chunks=chunks,

                        source_name=url,

                        source_type="URL"

                    )
                    
                    processed = True

        # =================================================
        # Google News Processing
        # =================================================

        if company_name:

            news = collect_news(

                company_name

            )

            for item in news:

                article_text = extract_article(

                    item["link"]

                )

                if not article_text:

                    article_text = item["title"]

                doc_id = insert_document(

                    "NEWS",

                    item["title"],

                    article_text

                )

                chunks = chunk_text(article_text)

                add_documents(

                    doc_id=doc_id,

                    chunks=chunks,

                    source_name=item["title"],

                    source_type="NEWS"

                )

                processed = True

        # =================================================
        # Refresh Application
        # =================================================

        if processed:

            st.session_state["upload_success"] = True

            st.rerun()

        else:

            st.warning(

                "No documents were processed."

            )

    return company_name