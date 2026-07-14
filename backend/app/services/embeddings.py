from collections.abc import Iterable
from typing import Protocol

from app.core.config import Settings
from app.services.errors import ExternalProviderError


class EmbeddingProvider(Protocol):
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """Return one embedding vector per input text."""


class LocalEmbeddingProvider:
    def __init__(self, settings: Settings) -> None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as exc:
            raise ExternalProviderError(
                "embedding",
                "sentence-transformers is not installed. Run python -m pip install -r backend/requirements.txt.",
            ) from exc

        self._model = SentenceTransformer(
            settings.local_embedding_model,
            local_files_only=settings.local_embedding_local_files_only,
        )
        self._batch_size = settings.embedding_batch_size

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        vectors: list[list[float]] = []
        for batch in _batched(texts, self._batch_size):
            encoded = self._model.encode(batch, normalize_embeddings=True)
            vectors.extend(vector.tolist() for vector in encoded)
        return vectors


def _batched(items: list[str], batch_size: int) -> Iterable[list[str]]:
    for index in range(0, len(items), batch_size):
        yield items[index : index + batch_size]
