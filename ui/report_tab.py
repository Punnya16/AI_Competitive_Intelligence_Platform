import streamlit as st

from reports.report_generator import generate_report
from exports.pdf_export import create_pdf_report


# ----------------------------------------------------------
# Generate Market Report
# ----------------------------------------------------------
# Creates an AI-generated report using all retrieved
# market intelligence related to the selected company.
#
# The generated report can be downloaded as a PDF.
# ----------------------------------------------------------

def render_report_tab(company_name):

    st.header(
        "📄 AI Market Report"
    )

    if st.button(

        "Generate Report",

        key="generate_report"

    ):

        with st.spinner(

            "Generating report..."

        ):

            report = generate_report(company_name)

        st.success(

            "Report Generated"

        )

        st.markdown(

            report["answer"]

        )
        
        pdf_path = create_pdf_report(

        report["answer"])
        
        with open(

        pdf_path,

        "rb") as pdf_file: st.download_button(

            label="⬇ Download PDF",

            data=pdf_file,

            file_name="Market_Intelligence_Report.pdf",

            mime="application/pdf"

        )
        
        st.success(

        f"Report saved to: {pdf_path}")