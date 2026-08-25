import os
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    PROJECT_NAME: str = "Adhikar AI"
    API_V1_STR: str = "/api"
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    EMBEDDING_MODEL_NAME: str = "sentence-transformers/all-MiniLM-L6-v2"
    FAISS_INDEX_PATH: str = os.getenv("FAISS_INDEX_PATH", "models/faiss.index")
    METADATA_PATH: str = os.getenv("METADATA_PATH", "models/metadata.pkl")
    DOCUMENTS_DIR: str = "data/acts"

settings = Settings()
