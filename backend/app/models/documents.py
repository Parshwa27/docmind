from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field


class DocumentMetadata(BaseModel):
    document_id: str
    source_name: str
    content_type: str
    source_path: str


class DocumentChunk(BaseModel):
    chunk_id: str
    document_id: str
    chunk_index: int
    text: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class ChunkSearchResult(BaseModel):
    chunk_id: str
    document_id: str
    chunk_index: int
    text: str
    distance: float
    metadata: dict[str, Any] = Field(default_factory=dict)


class IngestionResult(BaseModel):
    document: DocumentMetadata
    chunks: list[DocumentChunk]
    indexed: bool = False
    indexing_status: str = "skipped"
    stored_path: str | None = None


class LocalDocument(BaseModel):
    path: Path
    content_type: str
    source_name: str | None = None
