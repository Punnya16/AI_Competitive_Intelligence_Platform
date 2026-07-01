# ==========================================================
# TAB 4 : AI Market Report Generator
# ==========================================================
# Generates a professional Market Intelligence Report
# using the retrieved knowledge base.
#
# Report Sections
#
# • Executive Summary
# • Market Trends
# • Competitor Analysis
# • Risks
# • Opportunities
# • Strategic Recommendations
#
# Reports can be exported as PDF.
# ==========================================================

from rag.chain import (
    ask_market_ai
)


def generate_report(company=""):
    """
    Generate a professional
    market intelligence report.

    Parameters
    ----------
    company : str
        Company name entered by user.
        Optional.
    """

    # Remove extra spaces
    company = company.strip()

    # If no company is entered,
    # generate a general market report.
    if company:

        prompt = f"""
Generate a professional Market Intelligence Report.

Company:
{company}

Use ONLY the retrieved context.

Include the following sections:

1. Executive Summary

2. Market Trends

3. Competitor Analysis

4. Risks

5. Opportunities

6. Strategic Recommendations

7. Conclusion
"""

    else:

        prompt = """
Generate a professional Market Intelligence Report.

Use ONLY the retrieved context.

Include the following sections:

1. Executive Summary

2. Market Trends

3. Competitor Analysis

4. Risks

5. Opportunities

6. Strategic Recommendations

7. Conclusion
"""

    return ask_market_ai(
        prompt
    )