from pathlib import Path

from app.core.config import Settings
from app.models.documents import DocumentChunk
from app.services.ingestion import DocumentIngestionService


class FakeEmbeddingProvider:
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [[float(len(text)), 1.0] for text in texts]


class FakeVectorStore:
    def __init__(self) -> None:
        self.upserted: list[DocumentChunk] = []

    def upsert_chunks(
        self,
        chunks: list[DocumentChunk],
        vectors: list[list[float]],
    ) -> None:
        assert len(chunks) == len(vectors)
        self.upserted.extend(chunks)


def test_ingestion_service_with_fake_providers(tmp_path: Path) -> None:
    path = tmp_path / "doc.txt"
    path.write_text("DocMind turns documents into searchable chunks.", encoding="utf-8")
    vector_store = FakeVectorStore()
    service = DocumentIngestionService(
        settings=Settings(chunk_size=20, chunk_overlap=5),
        embedding_provider=FakeEmbeddingProvider(),
        vector_store=vector_store,
    )

    result = service.ingest_local_file(path=path, document_id="doc-123", index=True)

    assert result.indexed is True
    assert result.indexing_status == "indexed"
    assert result.document.source_name == "doc.txt"
    assert len(result.chunks) == len(vector_store.upserted)
