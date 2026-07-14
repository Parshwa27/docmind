from pydantic import BaseModel

from app.models.documents import DocumentChunk, DocumentMetadata


class IngestionResponse(BaseModel):
    document: DocumentMetadata
    chunk_count: int
    indexed: bool
    indexing_status: str
    stored_path: str
    chunks: list[DocumentChunk]
