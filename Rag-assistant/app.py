import streamlit as st
import os

from rag.loader import load_pdf
from rag.embeddings import create_vector_db
from rag.llm import get_qa_chain
from rag.database import save_chat, clear_chat

st.set_page_config(page_title="RAG Assistant")

st.title("📄 RAG Knowledge Assistant")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    os.makedirs("data/pdfs", exist_ok=True)
    pdf_path = f"data/pdfs/{uploaded_file.name}"

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.read())

    docs = load_pdf(pdf_path)
    vectordb = create_vector_db(docs)

    st.success("PDF processed successfully!")

    qa_chain = get_qa_chain(vectordb.as_retriever())

    question = st.text_input("Ask a question from this PDF")

    if question:
        answer = qa_chain.invoke(question)
        save_chat(question, answer)

        st.markdown("### Answer")
        st.write(answer)

if st.button("🗑 Clear Chat"):
    clear_chat()
    st.success("Chat cleared")
