# Document question answering with Gemini and FAISS

Upload a PDF, TXT, DOCX, JSON or XML file and ask a question about its contents. The app splits extracted text into chunks, creates embeddings with Google’s API and stores a FAISS index in the Streamlit session.

[Streamlit interface](app.py) · [File readers](data_ingestion.py) · [Text splitting](chunking.py) · [Vector index](vector_store.py)

## Run locally

Create a Python environment and set `GOOGLE_API_KEY` in your shell or a local, untracked `.env` file. The application imports LangChain’s classic question-answering chain and text splitters.

```bash
python -m pip install -r requirements.txt langchain-classic langchain-text-splitters
python -m streamlit run app.py
```

Check that your account has access to the embedding model in `vector_store.py` and the generation model in `app.py`. Document text is sent to the embedding service, so use files you have permission to share.

## How retrieval affects the answer

For each question, the app sends the two closest matching passages to Gemini. A question about one clause is a good first test. A summary of a long document may miss material outside those two passages. Compare the response with the original text.
