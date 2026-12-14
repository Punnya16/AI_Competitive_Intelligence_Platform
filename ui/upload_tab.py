"""
TAB 1 : Ingest (Upload & Data Collection)

Allows users to add:

• PDF Reports
• Website URLs
• Company News (Google News)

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

from utils.pdf_reader import extract_pdf_text
from utils.url_reader import extract_article
from utils.news_collector import collect_news
from utils.text_chunker import chunk_text

from database.db import insert_document
from vectorstore.chroma_manager import add_documents

from ui.components import html, section_header, panel_title


UPLOAD_DIR = "uploads"

PIPELINE_STEPS = [
    ("Extract", "Text is pulled from each PDF, web page and news article."),
    ("Store", "The full text is saved to the local SQLite library."),
    ("Chunk", "Documents are split into overlapping passages."),
    ("Embed", "Each passage is encoded with all-MiniLM-L6-v2."),
    ("Index", "Vectors are written to ChromaDB for semantic search."),
]


def _index(doc_id, text, source_name, source_type):
    chunks = chunk_text(text)
    add_documents(
        doc_id=doc_id,
        chunks=chunks,
        source_name=source_name,
        source_type=source_type,
    )
    return len(chunks)


def render_upload_tab():

    section_header(
        "Ingest sources",
        "Add reports, web pages and company news. Everything you add becomes "
        "searchable by the analyst and feeds the analytics and briefing report.",
    )

    # -----------------------------------------------------
    # Show success message after rerun
    # -----------------------------------------------------

    result = st.session_state.pop("upload_result", None)
    if result:
        st.success(
            f"Indexed {result['docs']} source{'s' if result['docs'] != 1 else ''} "
            f"as {result['chunks']} searchable passages."
        )

    form_col, info_col = st.columns([1.65, 1], gap="large")

    with form_col:

        with st.container(border=True):

            panel_title("Company", "Used for news collection and the briefing report")

            company_name = st.text_input(
                "Company name",
                key="company_name",
                placeholder="e.g. Tesla, Infosys, Nvidia",
                label_visibility="collapsed",
            )

            collect = st.toggle(
                "Collect the latest Google News coverage for this company",
                value=True,
                key="collect_news",
            )

        with st.container(border=True):

            panel_title("Reports", "PDF, up to 200 MB each")

            pdf_files = st.file_uploader(
                "Upload PDF reports",
                type=["pdf"],
                accept_multiple_files=True,
                label_visibility="collapsed",
            )

        with st.container(border=True):

            panel_title("Web pages", "One URL per line")

            url_text = st.text_area(
                "Paste URLs",
                placeholder="https://investor.example.com/q3-results\nhttps://www.example.com/press/launch",
                height=110,
                label_visibility="collapsed",
            )

        run = st.button(
            "Ingest and index sources",
            key="analyze",
            type="primary",
            width="stretch",
        )

    with info_col:

        steps = "".join(
            f'<li><span class="ci-step-num">{i}</span>'
            f'<div><b>{name}</b><p>{desc}</p></div></li>'
            for i, (name, desc) in enumerate(PIPELINE_STEPS, start=1)
        )

        html(
            f'<div class="ci-aside"><div class="ci-aside-title">What happens when you ingest</div>'
            f'<ol class="ci-steps">{steps}</ol>'
            f'<p class="ci-aside-foot">Sources are processed in order. News '
            f'collection can take a minute while articles are fetched.</p></div>'
        )

    # ----------------------------------------------------------
    # Processing
    # ----------------------------------------------------------

    if run:

        urls = [u.strip() for u in (url_text or "").splitlines() if u.strip()]
        want_news = bool(company_name and company_name.strip() and collect)

        if not pdf_files and not urls and not want_news:
            st.warning(
                "Add at least one PDF or URL, or enter a company name with "
                "news collection switched on."
            )
            return company_name

        docs, chunks = 0, 0

        with st.status("Ingesting sources…", expanded=True) as status:

            # =================================================
            # PDF Processing
            # =================================================

            if pdf_files:

                os.makedirs(UPLOAD_DIR, exist_ok=True)

                for pdf in pdf_files:

                    st.write(f"Reading {pdf.name}")

                    filepath = os.path.join(UPLOAD_DIR, pdf.name)

                    with open(filepath, "wb") as f:
                        f.write(pdf.read())

                    text = extract_pdf_text(filepath)

                    if text:
                        doc_id = insert_document(
                            source_type="PDF",
                            source_name=pdf.name,
                            content=text,
                        )
                        chunks += _index(doc_id, text, pdf.name, "PDF")
                        docs += 1
                    else:
                        st.write(f"No extractable text in {pdf.name}; skipped.")

            # =================================================
            # URL Processing
            # =================================================

            for url in urls:

                st.write(f"Fetching {url}")

                article_text = extract_article(url)

                if article_text:
                    doc_id = insert_document("URL", url, article_text)
                    chunks += _index(doc_id, article_text, url, "URL")
                    docs += 1
                else:
                    st.write(f"Could not read {url}; skipped.")

            # =================================================
            # Google News Processing
            # =================================================

            if want_news:

                st.write(f"Collecting news for {company_name.strip()}")

                news = collect_news(company_name)

                for item in news:

                    article_text = extract_article(item["link"])

                    if not article_text:
                        article_text = item["title"]

                    doc_id = insert_document("NEWS", item["title"], article_text)
                    chunks += _index(doc_id, article_text, item["title"], "NEWS")
                    docs += 1

            if docs:
                status.update(label=f"Indexed {docs} sources", state="complete")
            else:
                status.update(label="No sources could be processed", state="error")

        # =================================================
        # Refresh Application
        # =================================================

        if docs:
            st.session_state["upload_result"] = {"docs": docs, "chunks": chunks}
            st.rerun()
        else:
            st.warning(
                "None of the sources returned readable text. Check that PDFs "
                "contain selectable text and that URLs are publicly reachable."
            )

    return company_name
