"""
Competitor Detection
- Detect mentions of other competitor companies
"""

import re


def count_mentions(
    text,
    competitors
):

    counts = {}

    for company in competitors:

        matches = re.findall(

            company,

            text,

            flags=re.IGNORECASE
        )

        counts[
            company
        ] = len(matches)

    return counts