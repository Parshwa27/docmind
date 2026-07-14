from app.models.documents import ChunkSearchResult
from app.services.retrieval import RetrievalService


class FakeEmbeddingProvider:
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        assert texts == ["What is DocMind?"]
        return [[1.0, 2.0, 3.0]]


class FakeVectorStore:
    def similarity_search(
        self,
        query_vector: list[float],
        top_k: int,
        document_id: str | None = None,
    ) -> list[ChunkSearchResult]:
        assert query_vector == [1.0, 2.0, 3.0]
        assert top_k == 2
        assert document_id is None
        return [
            ChunkSearchResult(
                chunk_id="doc-1:0",
                document_id="doc-1",
                chunk_index=0,
                text="DocMind is a local RAG app.",
                distance=0.2,
                metadata={"source_name": "doc.txt"},
            )
        ]


def test_retrieval_service_retrieves_ranked_chunks() -> None:
    service = RetrievalService(
        embedding_provider=FakeEmbeddingProvider(),
        vector_store=FakeVectorStore(),
    )

    matches = service.retrieve(question="What is DocMind?", top_k=2)

    assert len(matches) == 1
    assert matches[0].text == "DocMind is a local RAG app."
