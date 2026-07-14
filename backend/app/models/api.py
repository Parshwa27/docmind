from pydantic import BaseModel, Field

from app.models.documents import ChunkSearchResult, DocumentChunk, DocumentMetadata


class IngestionResponse(BaseModel):
    document: DocumentMetadata
    chunk_count: int
    indexed: bool
    indexing_status: str
    stored_path: str
    chunks: list[DocumentChunk]


class RetrievalRequest(BaseModel):
    question: str = Field(min_length=1)
    top_k: int = Field(default=5, ge=1, le=20)
    document_id: str | None = None


class RetrievalResponse(BaseModel):
    question: str
    match_count: int
    matches: list[ChunkSearchResult]
