

from typing import List, Dict, Any
import os

from chromadb import Client
from chromadb.config import Settings as ChromaSettings

from app.core.config import settings


class ChromaVectorStore:
    """
    Wrapper around ChromaDB for storing and retrieving embeddings.
    Embeddings are persisted to disk and reused across sessions.
    """

    def __init__(self, collection_name: str = "website_chunks"):
        os.makedirs(settings.VECTOR_DB_DIR, exist_ok=True)

        self.client = Client(
            ChromaSettings(
                persist_directory=str(settings.VECTOR_DB_DIR),
                anonymized_telemetry=False
            )
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name
        )

    def add_documents(
        self,
        texts: List[str],
        embeddings: List[List[float]],
        metadatas: List[Dict[str, Any]],
        ids: List[str]
    ):
        """
        Store documents and embeddings in ChromaDB.
        """
        if not texts:
            return

        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )

        self.client.persist()

    def similarity_search(
        self,
        query_embedding: List[float],
        top_k: int = settings.TOP_K
    ) -> List[Dict]:
        """
        Retrieve top-k similar documents for a query embedding.
        """
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        matches = []
        for doc, meta in zip(documents, metadatas):
            matches.append({
                "text": doc,
                "metadata": meta
            })

        return matches