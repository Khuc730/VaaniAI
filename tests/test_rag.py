from src.pdf_loader import extract_text_from_pdf
from src.text_splitter import split_text
from src.vector_store import create_vector_store
from src.langchain_llm import chat_model
from src.rag import generate_rag_response


# Load PDF
with open("sample.pdf", "rb") as file:

    text = extract_text_from_pdf(file)


# Split text
chunks = split_text(text)


# Create vector store
vector_store = create_vector_store(chunks)


# Ask question
question = input("\nAsk a question about the PDF: ")


# Generate answer
answer = generate_rag_response(
    chat_model,
    vector_store,
    question
)


print("\nVaaniAI:")
print(answer)