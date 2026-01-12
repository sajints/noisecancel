import streamlit as st
from streamlit_chat import message
from langchain.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma.vectorstores import Chroma

@st.cache_resource
def load_vectorstore():
    loader_pdf = PyPDFLoader(r"C:\Users\sajin\Downloads\Intro+to+AI+-+Course+notes.pdf")
    docs_list = loader_pdf.load()
    embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    # Persist directory helps avoid re-embedding everything
    vectorstore = Chroma.from_documents(
        documents=docs_list, 
        embedding=embedding,
        persist_directory="./intro-to-ai"
    )
    return vectorstore

# vectorstore = load_vectorstore()
# retriever = vectorstore.as_retriever(search_type='mmr', search_kwargs={'k':1, 'lambda_mult':0.7})