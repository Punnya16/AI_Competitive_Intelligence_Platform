"""
PDF Export

Creates a professional PDF
from the generated market report.
"""

from datetime import datetime
import os

from reportlab.platypus import (

    SimpleDocTemplate,

    Paragraph,

    Spacer

)

from reportlab.lib.styles import (

    getSampleStyleSheet
)


def create_pdf_report(report_text):
    """
    Create Market Intelligence PDF.

    Returns
    -------
    filepath
    """

    os.makedirs(

        "generated_reports",

        exist_ok=True

    )

        # Generate unique filename using
    # current date and time.

    timestamp = datetime.now().strftime(

        "%Y%m%d_%H%M%S"

    )

    filename = (

        f"market_report_{timestamp}.pdf"

    )

    filepath = os.path.join(

        "generated_reports",

        filename

    )

    document = SimpleDocTemplate(

        filepath

    )

    styles = getSampleStyleSheet()

    story = []

    # ---------------------------------------
    # Title
    # ---------------------------------------

    story.append(

        Paragraph(

            "AI Market Intelligence Report",

            styles["Title"]

        )

    )

    story.append(

        Spacer(

            1,

            20

        )

    )

    # ---------------------------------------
    # Report Content
    # ---------------------------------------

    paragraphs = report_text.split("\n")

    for line in paragraphs:

        if line.strip():

            story.append(

                Paragraph(

                    line,

                    styles["BodyText"]

                )

            )

            story.append(

                Spacer(

                    1,

                    8

                )

            )

    document.build(

        story

    )

    return filepath