import streamlit as st
from dotenv import load_dotenv
import os

from data_ingestion import DataIngestion
from chunking import Chunking
from vector_store import VectorStore

from langchain_google_genai import GoogleGenerativeAI

from langchain_classic.chains.question_answering import load_qa_chain

st.set_page_config(
    page_title= "Basic RAG Application",
    layout= "wide"
)

st.title("Basic RAG Application")

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

# Dividing the screen into two columns: Left for Upload/Details, Right for Querying
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("File Upload & Details")
    
    uploaded_file = st.file_uploader(
        "Upload your files",
        type = ["pdf", "txt", "docx", "json", "xml"]
    )

    if uploaded_file:
        st.success(f"{uploaded_file.name} uploaded successfully")
        
        # Displaying file details
        st.write("**File Details:**")
        st.write(f"- **File Name:** {uploaded_file.name}")
        st.write(f"- **File Size:** {uploaded_file.size / 1024:.2f} KB")

    if uploaded_file and api_key:
        with st.spinner("Reading...."):
            try:
                text = DataIngestion.load(uploaded_file)

                # Check if text was extracted
                st.success(f"Uploaded: {uploaded_file.name}")
                st.write("Characters extracted:", len(text))

            except Exception as e:
                st.error(f"Error reading file: {e}")
                st.stop()

        with st.spinner("Chunking...."):
            text = Chunking.split(text)

        with st.spinner("Embeeding...."):
            db = VectorStore(api_key)

            st.session_state.vector_db = db.create_vetor_stores(chunks=text)

        st.success("Vector db created")

with col2:
    st.subheader("Query Area")
    
    question = st.text_input("Enquire your file: ")

    if question:

        if st.session_state.vector_db is None:

            st.warning("Please upload your files")
        else:

            docs = st.session_state.vector_db.similarity_search(
                question,
                k = 2
            )

            llm = GoogleGenerativeAI(
                model = "gemini-3.5-flash",
                google_api_key = api_key,
                temperature = 0.1
            )

            chain = load_qa_chain(
                llm,
                chain_type = "stuff"
            )

            response = chain.run(
                input_documents = docs,
                question = question
            )

            st.write("Retrived query: ")
            st.write(response)