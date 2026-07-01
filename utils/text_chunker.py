"""
Text Chunking

Splits large documents into
smaller overlapping chunks.

Smaller chunks improve
semantic retrieval quality.
"""


def chunk_text(

    text,

    chunk_size=500,

    overlap=100

):
    """
    Split text into overlapping chunks.
    """

    if not text:

        return []

    text = str(text).strip()

    if len(text) == 0:

        return []

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks