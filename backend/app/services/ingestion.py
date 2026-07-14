from pathlib import Path

from app.core.config import Settings
from app.models.documents import DocumentMetadata, IngestionResult
from app.services.chunking import chunk_text
from app.services.embeddings import EmbeddingProvider
from app.services.extractors import extract_text
from app.services.vector_store import VectorStore


def infer_content_type(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return "application/pdf"
    if suffix == ".md":
        return "text/markdown"
    if suffix == ".txt":
        return "text/plain"
    return "application/octet-stream"


class DocumentIngestionService:
    def __init__(
        self,
        settings: Settings,
        embedding_provider: EmbeddingProvider | None = None,
        vector_store: VectorStore | None = None,
    ) -> None:
        self._settings = settings
        self._embedding_provider = embedding_provider
        self._vector_store = vector_store

    def ingest_local_file(
        self,
        path: Path,
        document_id: str,
        source_name: str | None = None,
        content_type: str | None = None,
        index: bool = False,
    ) -> IngestionResult:
        text = extract_text(path)
        document = DocumentMetadata(
            document_id=document_id,
            source_name=source_name or path.name,
            content_type=content_type or infer_content_type(path),
            source_path=str(path),
        )
        chunks = chunk_text(
            text=text,
            document=document,
            chunk_size=self._settings.chunk_size,
            chunk_overlap=self._settings.chunk_overlap,
        )

        indexed = False
        indexing_status = "skipped"
        if index:
            if self._embedding_provider is None or self._vector_store is None:
                indexing_status = "missing_provider"
            else:
                vectors = self._embedding_provider.embed_texts([chunk.text for chunk in chunks])
                self._vector_store.upsert_chunks(chunks, vectors)
                indexed = True
                indexing_status = "indexed"

        return IngestionResult(
            document=document,
            chunks=chunks,
            indexed=indexed,
            indexing_status=indexing_status,
            stored_path=str(path),
        )
