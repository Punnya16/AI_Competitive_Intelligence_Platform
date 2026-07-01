"""
RAG Chain

This module performs Retrieval-Augmented Generation (RAG).

Workflow

User Question
        │
        ▼
Semantic Search (ChromaDB)
        │
        ▼
Retrieve Relevant Documents
        │
        ▼
Remove Duplicate Sources
        │
        ▼
Create Context
        │
        ▼
Prompt Template
        │
        ▼
ChatOllama (LLM)
        │
        ▼
Generate AI Answer

Using retrieved context reduces hallucinations
and produces grounded answers.
"""

# ----------------------------------------------------
# Imports
# ----------------------------------------------------

from llm.llm_client import (
    llm
)

from rag.prompt import (
    prompt
)

from vectorstore.chroma_manager import (
    search_documents
)

from langchain_core.output_parsers import (
    StrOutputParser
)


# ----------------------------------------------------
# Output Parser
# ----------------------------------------------------

parser = StrOutputParser()


# ----------------------------------------------------
# LangChain Pipeline
# ----------------------------------------------------

chain = (

    prompt

    |

    llm

    |

    parser

)


# ----------------------------------------------------
# Ask Market AI
# ----------------------------------------------------

def ask_market_ai(question):

    """
    Answers questions using RAG.

    Steps

    1. Retrieve relevant documents

    2. Remove duplicate sources

    3. Build context

    4. Send to LLM

    5. Return answer
    """

    # ----------------------------------------
    # Retrieve Documents
    # ----------------------------------------

    results = search_documents(

        question,

        n_results=10

    )

    documents = results.get(

        "documents",

        []

    )

    metadata = results.get(

        "metadatas",

        []

    )


    # ----------------------------------------
    # No documents
    # ----------------------------------------

    if not documents:

        return {

            "answer":

            "No documents were retrieved from the vector database.",

            "documents": [],

            "sources": []

        }


    if len(documents[0]) == 0:

        return {

            "answer":

            "No relevant documents were found.",

            "documents": [],

            "sources": []

        }


    # ----------------------------------------
    # Metadata Safety
    # ----------------------------------------

    if not metadata:

        metadata = [

            [None] * len(documents[0])

        ]


    # ----------------------------------------
    # Remove duplicate sources
    # ----------------------------------------

    seen_sources = set()

    unique_documents = []

    unique_sources = []


    for doc, meta in zip(

        documents[0],

        metadata[0]

    ):

        if meta is None:

            source = "Unknown Source"

        else:

            source = meta.get(

                "source_name",

                "Unknown Source"

            )


        if source not in seen_sources:

            seen_sources.add(source)

            unique_documents.append(doc)

            unique_sources.append(source)


    # ----------------------------------------
    # Build Context
    # ----------------------------------------

    context = ""

    for doc in unique_documents:

        context += doc[:2000]

        context += "\n\n"


    # ----------------------------------------
    # Generate AI Answer
    # ----------------------------------------

    try:

        answer = chain.invoke(

            {

                "context": context,

                "question": question

            }

        )

        return {

            "answer": answer,

            "documents": unique_documents,

            "sources": unique_sources

        }


    # ----------------------------------------
    #  Error
    # ----------------------------------------

    except Exception as e:

        return {

            "answer": f"""

        Error generating AI response.

        {e}

        Please verify that:

        1. GOOGLE_API_KEY is configured.

        2. The API key is valid.

        3. Internet connection is available.

        """,

            "documents": [],

            "sources": []

        }