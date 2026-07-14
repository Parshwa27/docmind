from typing import Protocol

from app.core.config import Settings
from app.models.documents import ChunkSearchResult, DocumentChunk
from app.services.errors import ExternalProviderError


class VectorStore(Protocol):
    def upsert_chunks(
        self,
        chunks: list[DocumentChunk],
        vectors: list[list[float]],
    ) -> None:
        """Persist chunk vectors and metadata."""

    def similarity_search(
        self,
        query_vector: list[float],
        top_k: int,
        document_id: str | None = None,
    ) -> list[ChunkSearchResult]:
        """Return chunks closest to the query vector."""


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

    def similarity_search(
        self,
        query_vector: list[float],
        top_k: int,
        document_id: str | None = None,
    ) -> list[ChunkSearchResult]:
        where = {"document_id": document_id} if document_id else None
        result = self._collection.query(
            query_embeddings=[query_vector],
            n_results=top_k,
            where=where,
            include=["documents", "metadatas", "distances"],
        )
        ids = result.get("ids", [[]])[0]
        documents = result.get("documents", [[]])[0]
        metadatas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]

        matches: list[ChunkSearchResult] = []
        for chunk_id, text, metadata, distance in zip(
            ids,
            documents,
            metadatas,
            distances,
            strict=True,
        ):
            safe_metadata = metadata or {}
            matches.append(
                ChunkSearchResult(
                    chunk_id=chunk_id,
                    document_id=str(safe_metadata.get("document_id", "")),
                    chunk_index=int(safe_metadata.get("chunk_index", 0)),
                    text=text or "",
                    distance=float(distance),
                    metadata=safe_metadata,
                )
            )
        return matches
