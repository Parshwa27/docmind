from fastapi import APIRouter, File, HTTPException, Query, UploadFile, status

from app.core.config import get_settings
from app.models.api import IngestionResponse
from app.services.embeddings import LocalEmbeddingProvider
from app.services.errors import DocMindError, ExternalProviderError
from app.services.ingestion import DocumentIngestionService
from app.services.storage import persist_upload
from app.services.vector_store import ChromaVectorStore

router = APIRouter(prefix="/ingest", tags=["ingestion"])


@router.post(
    "/documents",
    response_model=IngestionResponse,
    responses={
        502: {"description": "Local embedding or vector store failure"},
    },
)
async def ingest_document(
    file: UploadFile = File(...),
    index: bool = Query(default=False, description="Embed and upsert chunks to local Chroma"),
) -> IngestionResponse:
    settings = get_settings()
    document_id, stored_path = await persist_upload(file, settings.local_upload_dir)

    try:
        embedding_provider = None
        vector_store = None
        if index:
            embedding_provider = LocalEmbeddingProvider(settings)
            vector_store = ChromaVectorStore(settings)

        service = DocumentIngestionService(
            settings=settings,
            embedding_provider=embedding_provider,
            vector_store=vector_store,
        )
        result = service.ingest_local_file(
            path=stored_path,
            document_id=document_id,
            source_name=file.filename,
            content_type=file.content_type,
            index=index,
        )
    except ExternalProviderError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail={"stage": exc.stage, "message": str(exc)},
        ) from exc
    except DocMindError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return IngestionResponse(
        document=result.document,
        chunk_count=len(result.chunks),
        indexed=result.indexed,
        indexing_status=result.indexing_status,
        stored_path=result.stored_path or str(stored_path),
        chunks=result.chunks,
    )
