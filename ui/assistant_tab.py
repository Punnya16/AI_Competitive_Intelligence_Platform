# ==========================================================
# TAB 3 : Ask the analyst (RAG assistant)
# ==========================================================
# Uses Retrieval-Augmented Generation (RAG) powered by:
#
# • LangChain
# • ChromaDB
# • Sentence Transformers
# • Google Gemini
#
# Workflow
#
# User Question → Semantic Search → Retrieve Relevant Chunks
#               → Build Context → Gemini Response
#
# The assistant answers only from retrieved documents,
# reducing hallucinations. Conversation history is kept in
# session state so earlier answers stay on screen.
# ==========================================================

import streamlit as st

from rag.chain import ask_market_ai

from ui.components import html, safe, section_header, empty_state


SUGGESTED_QUESTIONS = [
    "What are the biggest risks mentioned across these sources?",
    "Summarise how competitors are positioning themselves.",
    "Which market trends come up most often?",
    "What opportunities should leadership prioritise next quarter?",
]


def _ask(question):
    with st.spinner("Searching the corpus and drafting an answer…"):
        result = ask_market_ai(question)
    st.session_state.setdefault("chat_history", []).append(
        {
            "question": question,
            "answer": result.get("answer", ""),
            "sources": result.get("sources", []),
        }
    )


def _render_turn(turn):
    html(
        f'<div class="ci-q"><span class="ci-q-label">You asked</span>'
        f'<p>{safe(turn["question"])}</p></div>'
    )
    with st.container(border=True):
        html('<div class="ci-a-label">Analyst</div>')
        st.markdown(turn["answer"])
        sources = turn.get("sources") or []
        if sources:
            chips = "".join(
                f'<span class="ci-cite"><b>{i}</b>{safe(s)}</span>'
                for i, s in enumerate(sources, start=1)
            )
            html(
                f'<div class="ci-cites"><span class="ci-cites-label">'
                f'Grounded in {len(sources)} source{"s" if len(sources) != 1 else ""}</span>{chips}</div>'
            )


def render_assistant_tab(has_documents=True):

    section_header(
        "Ask the analyst",
        "Ask questions in plain language. Answers are drawn only from the sources in your corpus, "
        "with the documents used listed under each answer.",
    )

    if not has_documents:
        empty_state(
            "The analyst has nothing to read yet",
            "Ingest at least one source, then come back to ask questions about it.",
        )
        return

    history = st.session_state.get("chat_history", [])

    # ------------------------------------------------------
    # Question input
    # ------------------------------------------------------

    with st.form("ask_form", clear_on_submit=True, border=False):
        q_col, b_col = st.columns([6, 1], vertical_alignment="bottom")
        with q_col:
            question = st.text_input(
                "Your question",
                placeholder="e.g. How is pricing pressure affecting margins?",
                label_visibility="collapsed",
            )
        with b_col:
            submitted = st.form_submit_button("Ask", type="primary", width="stretch")

    if submitted:
        if question.strip():
            _ask(question.strip())
            history = st.session_state["chat_history"]
        else:
            st.warning("Type a question first.")

    # ------------------------------------------------------
    # Suggested questions (only before the first question)
    # ------------------------------------------------------

    if not history:
        html('<div class="ci-suggest-label">Start with a common question</div>')
        cols = st.columns(2)
        for i, q in enumerate(SUGGESTED_QUESTIONS):
            if cols[i % 2].button(q, key=f"suggest_{i}", width="stretch"):
                _ask(q)
                st.rerun()
        return

    # ------------------------------------------------------
    # Conversation, newest first
    # ------------------------------------------------------

    top_l, top_r = st.columns([5, 1], vertical_alignment="center")
    top_l.caption(f"{len(history)} question{'s' if len(history) != 1 else ''} this session")
    if top_r.button("Clear", key="clear_chat", width="stretch"):
        st.session_state["chat_history"] = []
        st.rerun()

    for turn in reversed(history):
        _render_turn(turn)
