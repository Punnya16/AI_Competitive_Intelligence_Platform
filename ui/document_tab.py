# ==========================================================
# TAB 5 : Document Management
# ==========================================================
# Provides management of all uploaded documents.
#
# Features
#
# • View Stored Documents
# • Preview Document Content
# • Delete Documents
# • Remove Vector Embeddings
#
# Deleting a document removes it from:
#
# • SQLite Database
# • ChromaDB Vector Store
#
# ensuring both databases remain synchronized.
# ==========================================================


import streamlit as st

from database.db import delete_document
from vectorstore.chroma_manager import delete_document_vectors


def render_document_tab(df):

    st.header("📚 Document Management")

    st.caption(
        "Manage uploaded PDFs, URLs and News Articles"
    )

    if st.session_state.get("delete_success", False):

        st.success("✅ Document deleted successfully.")

        del st.session_state["delete_success"]

    if df.empty:

        st.info(
            "No documents uploaded yet."
        )

    else:

        st.dataframe(
            df,
            use_container_width=True
        )

        selected = st.selectbox(
            "Choose Document",
            df["ID"]
        )

        confirm_delete = st.checkbox(
            "⚠ I understand this action cannot be undone."
        )

        if st.button(
            "🗑 Delete Document",
            key="delete_document"
        ):

            if not confirm_delete:

                st.warning(
                    "Please confirm deletion first."
                )

            else:

                delete_document(selected)

                delete_document_vectors(selected)

                st.session_state["delete_success"] = True

                st.rerun() # rerun script after doc deleted to update doc table

        row = df[
            df["ID"] == selected
        ]

        with st.expander(
            "📄 Preview Document",
            expanded=True
        ):

            st.text_area(
                "",
                row.iloc[0]["Content"],
                height=350
            )