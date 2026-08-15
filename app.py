import streamlit as st

from src.langchain_llm import generate_response, chat_model
from src.pdf_loader import extract_text_from_pdf
from src.text_splitter import split_text
from src.vector_store import create_vector_store
from src.rag import generate_rag_response

st.set_page_config(
    page_title="VaaniAI",
    page_icon="🌍"
)

st.title("🌍 VaaniAI")
st.caption("Your multilingual AI assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None


if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None

with st.sidebar:
    st.header("VaaniAI")

    if st.button("➕ New Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("📄 Document")

    uploaded_file = st.file_uploader(
        "Upload a PDF",
        type=["pdf"]
    )

    if uploaded_file:

        if st.session_state.pdf_name != uploaded_file.name:

            with st.spinner("Reading PDF..."):

                pdf_text = extract_text_from_pdf(uploaded_file)

                chunks = split_text(pdf_text)

                vector_store = create_vector_store(chunks)

                st.session_state.vector_store = vector_store

                st.session_state.pdf_name = uploaded_file.name


            st.success("PDF ready for questions! 📚")


    else:

        st.success("PDF ready for questions! 📚")


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

user_message = st.chat_input("Ask me anything...")

if user_message:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    with st.chat_message("user"):
        st.write(user_message)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                if st.session_state.vector_store is not None:

                    response = generate_rag_response(chat_model,
                        st.session_state.vector_store,
                        user_message
                    )

                else:

                    response = generate_response(
                        st.session_state.messages
                    )

                st.write(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Error: {e}")