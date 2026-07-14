from app.models.documents import DocumentChunk, DocumentMetadata


def chunk_text(
    text: str,
    document: DocumentMetadata,
    chunk_size: int,
    chunk_overlap: int,
) -> list[DocumentChunk]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")
    if chunk_overlap < 0:
        raise ValueError("chunk_overlap must not be negative")
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    cleaned = " ".join(text.split())
    if not cleaned:
        return []

    chunks: list[DocumentChunk] = []
    start = 0
    index = 0
    while start < len(cleaned):
        end = min(start + chunk_size, len(cleaned))
        chunk_body = cleaned[start:end].strip()
        if chunk_body:
            chunk_id = f"{document.document_id}:{index}"
            chunks.append(
                DocumentChunk(
                    chunk_id=chunk_id,
                    document_id=document.document_id,
                    chunk_index=index,
                    text=chunk_body,
                    metadata={
                        "document_id": document.document_id,
                        "source_name": document.source_name,
                        "content_type": document.content_type,
                        "source_path": document.source_path,
                        "chunk_index": index,
                    },
                )
            )
            index += 1
        if end == len(cleaned):
            break
        start = end - chunk_overlap

    return chunks
