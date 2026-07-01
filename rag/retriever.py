"""
Load existing documents
from SQLite into ChromaDB.
"""

from database.db import (
    get_documents_for_indexing
)

from vectorstore.chroma_manager import (
    add_document
)


def index_all_documents():
    """
    Push all database documents
    into vector database.
    """

    documents = get_documents_for_indexing()

    for row in documents:

        doc_id = str(row[0])

        source_type = row[1]

        source_name = row[2]

        text = row[3]
        
        add_document(

            doc_id=doc_id,

            text=text,

            source_name=source_name,

            source_type=source_type

)