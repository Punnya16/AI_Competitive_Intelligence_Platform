"""
Extract text from article URLs.
"""

from newspaper import Article


def extract_article(url):

    try:

        article = Article(url)

        article.download()

        article.parse()

        return article.text

    except Exception as e:

        print(e)

        return ""