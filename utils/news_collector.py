"""
Google News RSS Collector
Collect news from Google News with given company name
"""

import feedparser


def collect_news(company):

    rss_url = (
        f"https://news.google.com/rss/search?q={company}"
    )

    feed = feedparser.parse(rss_url)

    articles = []

    for entry in feed.entries: # get title and link of news for the given company's entries

        articles.append({

            "title": entry.title,

            "link": entry.link

        })

    return articles