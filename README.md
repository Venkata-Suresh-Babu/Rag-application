# Contextiq-Rag-application
Simple AI-driven RAG application for reading, summarizing, and querying uploaded documents.

Its a Retrieval-Augmented Generation (RAG) application that enables users to upload documents and interact with them using natural language. The application extracts text from multiple file formats, converts the content into vector embeddings, stores them in a FAISS vector database, and uses Google's Gemini model to generate context-aware answers based on the uploaded documents.

This project demonstrates the complete RAG workflow using LangChain, Google Gemini, FAISS, and Streamlit.

# Features
- Upload documents in multiple formats:
    - PDF
    - TXT
    - DOCX
    - JSON
    - XML
- Automatic document parsing and text extraction
- Intelligent text chunking
- Vector embedding generation using Google AI Embeddings
- FAISS vector database for semantic search
- Natural language question answering using Google Gemini
- Interactive web interface built with Streamlit

# Technology Stack
- Python
- Streamlit
- LangChain
- Google Gemini API
- Google AI Embeddings
- FAISS
- PyPDF2
- python-docx

# Application Architecture

                    +---------------------+
                    |    Streamlit UI     |
                    |      (app.py)       |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    |    File Upload      |
                    |  (PDF/TXT/DOCX/     |
                    |    JSON/XML)        |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    |   Data Extraction   |
                    |   (data_ingestion.py)   |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    |   Text Chunking     |
                    |   (chunking.py)     |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    | Google Embeddings   |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    |   FAISS Vector DB   |
                    | (vector_store.py)   |
                    +----------+----------+
                               |
                 User Question  |
                               v
                    +---------------------+
                    | Similarity Search   |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    | Google Gemini LLM   |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    |   AI Generated      |
                    |      Response       |
                    +---------------------+



# Data Flow

1. The user uploads a supported document through the Streamlit interface.
2. The application extracts text from the uploaded file.
3. The extracted text is divided into smaller chunks using LangChain's Recursive Character Text Splitter.
4. Each chunk is converted into vector embeddings using Google AI Embeddings.
5. The embeddings are stored in a FAISS vector database.
6. The user submits a question related to the uploaded document.
7. FAISS retrieves the most relevant document chunks using semantic similarity.
8. The retrieved context and user question are passed to Google Gemini.
9. Gemini generates a context-aware response.
10. The answer is displayed in the Streamlit application.

---

## Inputs

### Supported Document Types

* PDF (.pdf)
* Text (.txt)
* Word (.docx)
* JSON (.json)
* XML (.xml)

### User Input

* Google Gemini API Key
* Document upload
* Natural language question

---

## Outputs

* Extracted document knowledge
* Relevant retrieved document chunks
* AI-generated answers based on the uploaded document
* Context-aware responses using Retrieval-Augmented Generation (RAG)

---

## Project Structure

```text
AI-File-Reader/
│
├── app.py
├── data_ingestion.py
├── chunking.py
├── vector_store.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

## How to run

1. Clone the repository.

2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:

```text
GOOGLE_API_KEY=your_google_api_key
```
Create a **API key** in **Google AI Studio**

4. Start the Streamlit application:

bash [Terminal]
streamlit run app.py

5. Upload a document and begin asking questions.


## Future Enhancements

* Support multiple document uploads
* Persistent vector database storage
* Conversation memory
* Source citations for answers
* Streaming AI responses
* Evaluation metrics using Ragas or DeepEval
* Authentication and user management
* Cloud deployment with Streamlit Community Cloud

---

## Summary

AI File Reader demonstrates an end-to-end Retrieval-Augmented Generation (RAG) pipeline for document-based question answering. By combining LangChain, Google Gemini, FAISS, and Streamlit, the application enables users to efficiently search, retrieve, and understand information from unstructured documents through a simple conversational interface. The project serves as a practical example of building AI-powered knowledge retrieval systems that can be extended for enterprise search, document intelligence, and internal knowledge management use cases.

