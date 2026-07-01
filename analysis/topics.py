"""
Topic Extraction
"""

from sklearn.feature_extraction.text import (
    CountVectorizer
)


def extract_topics(
    documents,
    n_topics=10
):

    cleaned_documents = []

    for doc in documents:

        if doc is None:
            continue

        text = str(doc).strip()

        if len(text) < 3:
            continue

        cleaned_documents.append(text)

    if len(cleaned_documents) == 0:
        return []

    try:

        vectorizer = CountVectorizer(
            stop_words="english",
            max_features=n_topics
        )

        matrix = vectorizer.fit_transform(
            cleaned_documents
        )

        return list(
            vectorizer.get_feature_names_out()
        )

    except Exception as e:

        print(
            f"Topic Extraction Error: {e}"
        )

        return []