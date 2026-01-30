from typing import List
import os

from app.core.config import settings
from app.embeddings.embedder import Embedder
from app.vectorstore.chroma_store import ChromaVectorStore
from app.llm.prompt import STRICT_SYSTEM_PROMPT, QA_PROMPT_TEMPLATE

from openai import OpenAI


class QAChain:
    """
    Handles retrieval-augmented question answering.
    Ensures answers are strictly grounded in website content.
    """

    def __init__(self):
        self.embedder = Embedder()
        self.vector_store = ChromaVectorStore()
        self.client = None  # lazy init

    def _get_client(self):
        if self.client is None:
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise RuntimeError("OPENAI_API_KEY is not set")
            self.client = OpenAI(api_key=api_key)
        return self.client

    def _build_context(self, docs: List[dict]) -> str:
        """
        Combine retrieved documents into a single context string.
        """
        if not docs:
            return ""

        return "\n\n".join(
            f"[Source: {d['metadata'].get('url', '')}]\n{d['text']}"
            for d in docs
        )

    def answer(self, question: str) -> str:
        """
        Generate an answer to a question using retrieved website content.
        """

        # Step 1: Embed the question
        query_embedding = self.embedder.embed_texts([question])[0]

        # Step 2: Retrieve relevant chunks
        retrieved_docs = self.vector_store.similarity_search(
            query_embedding=query_embedding,
            top_k=settings.TOP_K
        )

        # Step 3: Build context
        context = self._build_context(retrieved_docs)

        # Step 4: If no context found, return mandatory fallback
        if not context.strip():
            return "The answer is not available on the provided website."

        # Step 5: Call LLM
        if settings.LLM_PROVIDER == "openai":
            client = self._get_client()
            completion = client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[
                    {"role": "system", "content": STRICT_SYSTEM_PROMPT},
                    {
                        "role": "user",
                        "content": QA_PROMPT_TEMPLATE.format(
                            context=context,
                            question=question
                        )
                    }
                ],
                temperature=0
            )

            return completion.choices[0].message.content.strip()

        # Safety fallback
        return "The answer is not available on the provided website."