# ==========================================================
# TAB 5 : Library (Document Management)
# ==========================================================
# Provides management of all ingested documents.
#
# Features
#
# • Filter and search stored documents
# • Preview document content
# • Delete documents
# • Remove vector embeddings
#
# Deleting a document removes it from:
#
# • SQLite Database
# • ChromaDB Vector Store
#
# ensuring both databases remain synchronized.
# ==========================================================

import pandas as pd
import streamlit as st

from database.db import delete_document
from vectorstore.chroma_manager import delete_document_vectors

from ui.components import (
    html,
    safe,
    section_header,
    panel_title,
    empty_state,
    source_badge,
    SOURCE_LABELS,
)


def render_document_tab(df):

    section_header(
        "Library",
        "Every source in the corpus. Preview extracted text or remove a source from search and analytics.",
    )

    deleted = st.session_state.pop("deleted_doc", None)
    if deleted:
        st.success(f"Removed “{deleted}” from the library and the vector index.")

    if df.empty:
        empty_state(
            "Your library is empty",
            "Sources you ingest will be listed here with their extracted text.",
        )
        return

    lib = df.copy()
    lib["Type"] = lib["Source Type"].astype(str).str.upper().map(
        lambda t: SOURCE_LABELS.get(t, t.title())
    )
    lib["Words"] = lib["Content"].astype(str).str.split().str.len()
    lib["Created"] = pd.to_datetime(lib["Created"], errors="coerce")

    # ------------------------------------------------------
    # Filters
    # ------------------------------------------------------

    f1, f2 = st.columns([2.2, 1], vertical_alignment="bottom")
    with f1:
        query = st.text_input(
            "Search sources",
            placeholder="Search by name or text",
            label_visibility="collapsed",
        )
    with f2:
        types = st.multiselect(
            "Source type",
            options=sorted(lib["Type"].unique()),
            placeholder="All source types",
            label_visibility="collapsed",
        )

    view = lib
    if types:
        view = view[view["Type"].isin(types)]
    if query.strip():
        q = query.strip()
        view = view[
            view["Source Name"].astype(str).str.contains(q, case=False, regex=False)
            | view["Content"].astype(str).str.contains(q, case=False, regex=False)
        ]

    st.caption(f"Showing {len(view)} of {len(lib)} sources")

    st.dataframe(
        view[["ID", "Type", "Source Name", "Words", "Created"]],
        hide_index=True,
        width="stretch",
        height=min(38 + 35 * len(view), 330),
        column_config={
            "ID": st.column_config.NumberColumn("ID", width="small", format="%d"),
            "Type": st.column_config.TextColumn("Type", width="small"),
            "Source Name": st.column_config.TextColumn("Source", width="large"),
            "Words": st.column_config.NumberColumn("Words", format="%d", width="small"),
            "Created": st.column_config.DatetimeColumn("Added", format="D MMM YYYY, HH:mm"),
        },
    )

    if view.empty:
        return

    # ------------------------------------------------------
    # Preview + delete
    # ------------------------------------------------------

    labels = {
        int(r["ID"]): f'{int(r["ID"])}  {str(r["Source Name"])[:90]}'
        for _, r in view.iterrows()
    }

    selected = st.selectbox(
        "Select a source",
        options=list(labels.keys()),
        format_func=lambda i: labels[i],
    )

    row = lib[lib["ID"] == selected].iloc[0]

    prev_col, act_col = st.columns([2.4, 1], gap="large")

    with prev_col:
        with st.container(border=True):
            added = row["Created"].strftime("%d %b %Y, %H:%M") if pd.notna(row["Created"]) else "Unknown"
            html(
                f'<div class="ci-preview-head">{source_badge(row["Source Type"])}'
                f'<span class="ci-preview-name">{safe(row["Source Name"])}</span></div>'
                f'<div class="ci-preview-meta">{int(row["Words"]):,} words, added {safe(added)}</div>'
            )
            st.text_area(
                "Extracted text",
                row["Content"],
                height=260,
                disabled=True,
                label_visibility="collapsed",
                key=f"preview_{selected}",
            )

    with act_col:
        with st.container(border=True):
            panel_title("Remove source")
            html(
                '<p class="ci-muted">Deletes the stored text and its vectors. Answers, '
                'analytics and briefs will no longer use it. This cannot be undone.</p>'
            )
            confirm = st.checkbox("I understand this is permanent", key=f"confirm_{selected}")
            if st.button(
                "Delete source",
                key="delete_document",
                disabled=not confirm,
                width="stretch",
            ):
                delete_document(selected)
                delete_document_vectors(selected)
                st.session_state["deleted_doc"] = str(row["Source Name"])[:80]
                st.rerun()
