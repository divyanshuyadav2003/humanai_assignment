

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl

from app.crawler.web_loader import WebLoader
from app.crawler.html_cleaner import HTMLCleaner
from app.processing.chunker import TextChunker
from app.embeddings.embedder import Embedder
from app.vectorstore.chroma_store import ChromaVectorStore
import uuid

router = APIRouter(prefix="/index", tags=["Indexing"])


class IndexRequest(BaseModel):
    url: HttpUrl


class IndexResponse(BaseModel):
    success: bool
    message: str


@router.post("/", response_model=IndexResponse)
def index_website(payload: IndexRequest):
    url = str(payload.url)

    try:
        # 1. Crawl website
        loader = WebLoader(base_url=url)
        pages = loader.crawl()

        if not pages:
            raise ValueError("No content could be extracted from the website")

        cleaner = HTMLCleaner()
        chunker = TextChunker()
        embedder = Embedder()
        vector_store = ChromaVectorStore()

        all_texts = []
        all_embeddings = []
        all_metadatas = []
        all_ids = []

        # 2. Clean, chunk, and prepare data
        for page in pages:
            cleaned_text = cleaner.clean(page["text"])

            if not cleaned_text:
                continue

            metadata = {
                "url": page["url"],
                "title": page.get("title", "")
            }

            chunks = chunker.chunk_text(
                text=cleaned_text,
                metadata=metadata
            )

            for chunk in chunks:
                all_texts.append(chunk["text"])
                all_metadatas.append(chunk["metadata"])
                all_ids.append(str(uuid.uuid4()))

        if not all_texts:
            raise ValueError("No valid text chunks generated from website")

        # 3. Generate embeddings
        all_embeddings = embedder.embed_texts(all_texts)

        # 4. Store in vector database
        vector_store.add_documents(
            texts=all_texts,
            embeddings=all_embeddings,
            metadatas=all_metadatas,
            ids=all_ids
        )

        return IndexResponse(
            success=True,
            message=f"Website indexed successfully. {len(all_texts)} chunks stored."
        )

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Indexing failed: {str(e)}"
        )