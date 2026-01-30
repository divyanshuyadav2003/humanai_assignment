

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """
    Central configuration for backend services.
    """

    # Project paths
    BASE_DIR = Path(__file__).resolve().parents[3]
    DATA_DIR = BASE_DIR / "backend" / "data"
    VECTOR_DB_DIR = DATA_DIR / "chroma"

    # Embedding configuration
    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # LLM configuration
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

    # Chunking configuration
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 800))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 150))

    # Retrieval configuration
    TOP_K = int(os.getenv("TOP_K", 5))

    # API configuration
    API_TITLE = "Website Chatbot API"
    API_VERSION = "1.0.0"

    # Safety / Guardrails
    STRICT_WEBSITE_ONLY = True


settings = Settings()