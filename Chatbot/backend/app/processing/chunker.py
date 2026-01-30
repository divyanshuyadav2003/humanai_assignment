

from typing import List, Dict
from app.core.config import settings


class TextChunker:
    """
    Splits cleaned text into overlapping semantic chunks
    suitable for embedding and retrieval.
    """

    def __init__(
        self,
        chunk_size: int = settings.CHUNK_SIZE,
        chunk_overlap: int = settings.CHUNK_OVERLAP
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size")

    def chunk_text(
        self,
        text: str,
        metadata: Dict
    ) -> List[Dict]:
        """
        Split text into chunks while preserving metadata.
        """
        chunks = []
        start = 0
        text_length = len(text)

        while start < text_length:
            end = start + self.chunk_size
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "metadata": metadata
                })

            start = end - self.chunk_overlap

            if start < 0:
                start = 0

        return chunks