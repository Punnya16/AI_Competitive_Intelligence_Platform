"""
Prompt Template

Controls how retrieved
documents are given
to the LLM.
"""

from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
"""
You are an AI Market Intelligence Assistant.

Answer ONLY using the context below.

If the answer is not available,

say

"I could not find that information."

Context

{context}

Question

{question}

Answer:
"""
)