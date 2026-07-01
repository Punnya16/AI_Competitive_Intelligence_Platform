# ==========================================================
# TAB 3 : AI Market Intelligence Assistant
# ==========================================================
# Uses Retrieval-Augmented Generation (RAG)
# powered by:
#
# • LangChain
# • ChromaDB
# • Sentence Transformers
# • Google Gemini
#
# Workflow
#
# User Question
#        ↓
# Semantic Search
#        ↓
# Retrieve Relevant Chunks
#        ↓
# Build Context
#        ↓
# Gemini Response
#
# The assistant answers only from retrieved documents,
# reducing hallucinations.
# ==========================================================

import streamlit as st

from rag.chain import ask_market_ai

def render_assistant_tab():
    
# ==========================================================
# AI Market Intelligence Assistant
# ==========================================================
# Uses LangChain + ChromaDB + Gemini
# to answer questions using uploaded
# documents.
# ==========================================================
    st.header(
        "🤖 AI Market Intelligence Assistant"
    )

    question = st.text_input(

        "Ask anything about the uploaded reports or company news"

    )

    if st.button(

        "Ask AI",

        key="ask_ai"

    ):

        if question.strip():

            with st.spinner(

                "Searching documents and generating AI response..."

            ):

                result = ask_market_ai(
                    question
                )

            # -----------------------------------
            # AI Answer
            # -----------------------------------

            st.markdown(
                "## 🤖 AI Answer"
            )

            st.write(
                result["answer"]
            )

            # -----------------------------------
            # Retrieved Sources
            # -----------------------------------

            if len(result["sources"]) > 0:

                st.markdown(
                    "## 📚 Retrieved Sources"
                )

                for i, source in enumerate(

                    result["sources"]

                ):

                    with st.expander(

                        f"Source {i+1}"

                    ):

                        st.write(
                            source
                        )

        else:

            st.warning(

                "Please enter a question."

            )