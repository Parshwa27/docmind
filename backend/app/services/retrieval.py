from app.models.documents import ChunkSearchResult
from app.services.embeddings import EmbeddingProvider
from app.services.vector_store import VectorStore


class RetrievalService:
    def __init__(
        self,
        embedding_provider: EmbeddingProvider,
        vector_store: VectorStore,
    ) -> None:
        self._embedding_provider = embedding_provider
        self._vector_store = vector_store

    def retrieve(
        self,
        question: str,
        top_k: int,
        document_id: str | None = None,
    ) -> list[ChunkSearchResult]:
        query_vector = self._embedding_provider.embed_texts([question])[0]
        return self._vector_store.similarity_search(
            query_vector=query_vector,
            top_k=top_k,
            document_id=document_id,
        )
