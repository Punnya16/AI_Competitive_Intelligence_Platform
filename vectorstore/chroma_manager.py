"""
ChromaDB stores vector embeddings of documents.

Instead of searching exact words,
we search semantic meaning.

Example:

Query:
"How is Nike performing?"

Can retrieve:

"Nike reported revenue growth" even if the exact words do not match.
"""


"""
ChromaDB Manager

Responsible for:

1. Creating vector database
2. Creating embeddings
3. Storing document vectors
4. Semantic retrieval

Will be connected to retriever.py
"""


"""
Embedding Model

all-MiniLM-L6-v2 converts text
into dense vectors.

Similar meaning →
Similar vectors

This enables semantic retrieval
instead of keyword matching.
"""

import chromadb
import streamlit as st

from sentence_transformers import (
    SentenceTransformer
)


# Lightweight embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# Persistent Chroma database
client = chromadb.PersistentClient(
    path="chroma_db"
)


collection = client.get_or_create_collection(
    name="market_documents"
)


# -----------------------------------------------------
# Add Document Chunks
# -----------------------------------------------------

def add_documents(
    doc_id,
    chunks,
    source_name,
    source_type
):
    """
    Stores all chunks of one document in a
    single ChromaDB operation.

    Workflow

    Chunks
        ↓
    Batch Embeddings
        ↓
    Batch Insert
    """

    if not chunks:
        return

    # Remove empty chunks
    chunks = [

        str(chunk).strip()

        for chunk in chunks

        if str(chunk).strip()

    ]

    if len(chunks) == 0:

        return

    # ------------------------------------------
    # Generate embeddings for ALL chunks together
    # ------------------------------------------

    embeddings = embedding_model.encode(

        chunks,

        show_progress_bar=False

    ).tolist()

    # ------------------------------------------
    # Create unique ids
    # ------------------------------------------

    ids = [

        f"{doc_id}_{i}"

        for i in range(len(chunks))

    ]

    # ------------------------------------------
    # Metadata
    # ------------------------------------------

    metadatas = [

        {

            "source_name": source_name,

            "source_type": source_type

        }

        for _ in chunks

    ]

    # ------------------------------------------
    # Store everything in ONE database call
    # ------------------------------------------

    collection.add(

        ids=ids,

        documents=chunks,

        embeddings=embeddings,

        metadatas=metadatas

    )


# -----------------------------------------------------
# Semantic Search
# -----------------------------------------------------

def search_documents(
    query,
    n_results=5
):
    """
    Search most relevant documents.
    """

    query_embedding = embedding_model.encode(

    query,

    show_progress_bar=False).tolist()

    results = collection.query(

        query_embeddings=[
            query_embedding
        ],

        n_results=n_results,

        include=[

            "documents",

            "metadatas",

            "distances"

        ]

    )

    return results



# ----------------------------------------------------------
# Delete Document
# ----------------------------------------------------------
# Removes the selected document from:
#
# • SQLite database
# • ChromaDB vector database
#
# A confirmation checkbox is required to avoid
# accidental deletion.
# ----------------------------------------------------------

def delete_document_vectors(doc_id):
    """
    Delete every chunk belonging
    to one document.

    Example

    Document ID

    15

    Deletes

    15_0

    15_1

    15_2
    """

    results = collection.get()

    ids = results["ids"]

    ids_to_delete = []

    prefix = f"{doc_id}_"

    for vector_id in ids:

        if vector_id.startswith(prefix):

            ids_to_delete.append(vector_id)

    if ids_to_delete:

        collection.delete(

            ids=ids_to_delete

        )
        
        
# -----------------------------------------------------
# Delete Entire Collection
# -----------------------------------------------------

def reset_vector_database():
    """
    Deletes all vectors.

    Useful when rebuilding
    the vector database.
    """

    global collection

    client.delete_collection(
        "market_documents"
    )

    collection = client.get_or_create_collection(
        "market_documents"
    )