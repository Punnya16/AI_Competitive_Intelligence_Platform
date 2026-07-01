"""
Conversation Memory

Stores previous user questions
and AI responses.

Allows the AI assistant to
remember the conversation.
"""

from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(

    return_messages=True

)

memory.save_context(

    {"input": question},

    {"output": answer}

)