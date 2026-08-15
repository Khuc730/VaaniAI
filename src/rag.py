from langchain_core.messages import SystemMessage, HumanMessage


def generate_rag_response(chat_model, vector_store, question):

    # Retrieve relevant documents
    documents = vector_store.similarity_search(
        question,
        k=3
    )

    # Combine retrieved text
    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    system_prompt = f"""
You are VaaniAI, a helpful AI assistant.

Answer the user's question using the provided document context.

Rules:

1. Use the document context as the primary source.
2. Do not invent information that is not present in the context.
3. If the answer cannot be found in the document, say:
   "I couldn't find the answer in the uploaded document."
4. Keep the answer clear and beginner-friendly.

DOCUMENT CONTEXT:

{context}
"""

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=question)
    ]

    response = chat_model.invoke(messages)

    return response.content