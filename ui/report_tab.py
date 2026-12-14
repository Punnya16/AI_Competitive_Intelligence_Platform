# ==========================================================
# TAB 4 : Briefing report
# ==========================================================
# Creates an AI-generated market intelligence report using
# the retrieved corpus for the selected company. The report
# stays on screen across reruns and can be downloaded as PDF.
# ==========================================================

from datetime import datetime

import streamlit as st

from reports.report_generator import generate_report
from exports.pdf_export import create_pdf_report

from ui.components import html, safe, section_header, empty_state


REPORT_SECTIONS = [
    "Executive summary",
    "Market trends",
    "Competitor analysis",
    "Risks",
    "Opportunities",
    "Strategic recommendations",
    "Conclusion",
]


def render_report_tab(company_name, has_documents=True):

    section_header(
        "Briefing report",
        "Generate a structured market intelligence brief from the corpus and export it as a PDF.",
    )

    if not has_documents:
        empty_state(
            "No sources to brief from",
            "Ingest reports, web pages or news first. The brief only uses material in your corpus.",
        )
        return

    company = (company_name or "").strip()

    setup_col, doc_col = st.columns([1, 2.2], gap="large")

    with setup_col:
        sections = "".join(
            f'<li><span class="ci-step-num">{i}</span><div><b>{s}</b></div></li>'
            for i, s in enumerate(REPORT_SECTIONS, start=1)
        )
        subject = (
            f'<div class="ci-subject"><span>Subject</span><b>{safe(company)}</b></div>'
            if company else
            '<div class="ci-subject ci-subject-none"><span>Subject</span>'
            '<b>Whole corpus</b><em>Set a company on the Ingest tab to focus the brief.</em></div>'
        )
        html(
            f'<div class="ci-aside">{subject}'
            f'<div class="ci-aside-title">Sections in the brief</div>'
            f'<ol class="ci-steps ci-steps-compact">{sections}</ol></div>'
        )

        if st.button(
            "Generate briefing",
            key="generate_report",
            type="primary",
            width="stretch",
        ):
            with st.spinner("Retrieving evidence and drafting the brief…"):
                report = generate_report(company)

            answer = report.get("answer", "")
            pdf_path = create_pdf_report(answer)

            st.session_state["report"] = {
                "answer": answer,
                "sources": report.get("sources", []),
                "company": company or "Whole corpus",
                "generated": datetime.now().strftime("%d %b %Y, %H:%M"),
                "pdf_path": pdf_path,
            }

    with doc_col:
        report = st.session_state.get("report")

        if not report:
            empty_state(
                "No brief generated yet",
                "Choose Generate briefing to draft a report. It will appear here, ready to download.",
            )
            return

        n_src = len(report["sources"])
        html(
            f'<div class="ci-doc-head">'
            f'<div><div class="ci-doc-kicker">Market intelligence brief</div>'
            f'<div class="ci-doc-title">{safe(report["company"])}</div></div>'
            f'<div class="ci-doc-meta">Generated {safe(report["generated"])}<br>'
            f'{n_src} source{"s" if n_src != 1 else ""} cited</div></div>'
        )

        with st.container(border=True):
            st.markdown(report["answer"])

        with open(report["pdf_path"], "rb") as pdf_file:
            st.download_button(
                label="Download PDF",
                data=pdf_file.read(),
                file_name="Market_Intelligence_Report.pdf",
                mime="application/pdf",
                type="primary",
            )
