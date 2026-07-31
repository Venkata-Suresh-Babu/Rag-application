from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
import dotenv

class VectorStore:

    def __init__(self, api_key):

        self.embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-2-preview", 
        google_api_key=api_key
        )

    def create_vetor_stores(self, chunks):

        db = FAISS.from_texts(
            chunks,
            embedding= self.embeddings
        )
        return db