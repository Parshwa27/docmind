from typing import Protocol

from app.core.config import Settings
from app.models.documents import DocumentChunk
from app.services.errors import ExternalProviderError


class VectorStore(Protocol):
    def upsert_chunks(
        self,
        chunks: list[DocumentChunk],
        vectors: list[list[float]],
    ) -> None:
        """Persist chunk vectors and metadata."""


class ChromaVectorStore:
    def __init__(self, settings: Settings) -> None:
        try:
            import chromadb
        except ImportError as exc:
            raise ExternalProviderError(
                "vector_indexing",
                "chromadb is not installed. Run python -m pip install -r backend/requirements.txt.",
            ) from exc

        settings.chroma_persist_dir.mkdir(parents=True, exist_ok=True)
        self._client = chromadb.PersistentClient(path=str(settings.chroma_persist_dir))
        self._collection = self._client.get_or_create_collection(
            name=settings.chroma_collection_name
        )

    def upsert_chunks(
        self,
        chunks: list[DocumentChunk],
        vectors: list[list[float]],
    ) -> None:
        if len(chunks) != len(vectors):
            raise ValueError("chunks and vectors must have the same length")
        if not chunks:
            return

        self._collection.upsert(
            ids=[chunk.chunk_id for chunk in chunks],
            embeddings=vectors,
            documents=[chunk.text for chunk in chunks],
            metadatas=[chunk.metadata for chunk in chunks],
        )
