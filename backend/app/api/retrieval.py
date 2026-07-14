from fastapi import APIRouter, HTTPException, status

from app.core.config import get_settings
from app.models.api import RetrievalRequest, RetrievalResponse
from app.services.embeddings import LocalEmbeddingProvider
from app.services.errors import ExternalProviderError
from app.services.retrieval import RetrievalService
from app.services.vector_store import ChromaVectorStore

router = APIRouter(prefix="/retrieve", tags=["retrieval"])


@router.post(
    "",
    response_model=RetrievalResponse,
    responses={502: {"description": "Local embedding or vector store failure"}},
)
def retrieve_chunks(request: RetrievalRequest) -> RetrievalResponse:
    settings = get_settings()
    try:
        service = RetrievalService(
            embedding_provider=LocalEmbeddingProvider(settings),
            vector_store=ChromaVectorStore(settings),
        )
        matches = service.retrieve(
            question=request.question,
            top_k=request.top_k,
            document_id=request.document_id,
        )
    except ExternalProviderError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail={"stage": exc.stage, "message": str(exc)},
        ) from exc

    return RetrievalResponse(
        question=request.question,
        match_count=len(matches),
        matches=matches,
    )
