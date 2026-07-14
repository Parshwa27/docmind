from fastapi.testclient import TestClient

from app.api import ingestion, retrieval
from app.main import create_app
from app.models.documents import ChunkSearchResult


def test_non_health_routes_are_versioned() -> None:
    client = TestClient(create_app())

    versioned_response = client.post(
        "/api/v1/ingest/documents",
        files={"file": ("note.txt", b"hello docmind", "text/plain")},
    )
    unversioned_response = client.post(
        "/api/ingest/documents",
        files={"file": ("note.txt", b"hello docmind", "text/plain")},
    )

    assert versioned_response.status_code == 200
    assert unversioned_response.status_code == 404


def test_health_route_stays_unversioned() -> None:
    client = TestClient(create_app())

    assert client.get("/health").status_code == 200
    assert client.get("/api/v1/health").status_code == 404


def test_swagger_ui_path_is_available() -> None:
    client = TestClient(create_app())

    response = client.get("/swagger-ui/index.html")

    assert response.status_code == 200
    assert "Swagger UI" in response.text


def test_indexing_uses_local_providers(monkeypatch) -> None:
    class FakeLocalEmbeddingProvider:
        def __init__(self, *_args, **_kwargs) -> None:
            pass

        def embed_texts(self, texts):
            return [[float(len(text)), 1.0] for text in texts]

    class FakeChromaVectorStore:
        def __init__(self, *_args, **_kwargs) -> None:
            self.upserted = []
            pass

        def upsert_chunks(self, chunks, vectors) -> None:
            assert len(chunks) == len(vectors)
            self.upserted.extend(chunks)

    monkeypatch.setattr(ingestion, "LocalEmbeddingProvider", FakeLocalEmbeddingProvider)
    monkeypatch.setattr(ingestion, "ChromaVectorStore", FakeChromaVectorStore)
    client = TestClient(create_app())

    response = client.post(
        "/api/v1/ingest/documents?index=true",
        files={"file": ("note.txt", b"hello docmind", "text/plain")},
    )

    assert response.status_code == 200
    assert response.json()["indexed"] is True
    assert response.json()["indexing_status"] == "indexed"


def test_retrieval_route_returns_matches(monkeypatch) -> None:
    class FakeLocalEmbeddingProvider:
        def __init__(self, *_args, **_kwargs) -> None:
            pass

        def embed_texts(self, texts):
            return [[float(len(texts[0])), 1.0]]

    class FakeChromaVectorStore:
        def __init__(self, *_args, **_kwargs) -> None:
            pass

        def similarity_search(self, query_vector, top_k, document_id=None):
            assert query_vector == [13.0, 1.0]
            assert top_k == 3
            assert document_id == "doc-1"
            return [
                ChunkSearchResult(
                    chunk_id="doc-1:0",
                    document_id="doc-1",
                    chunk_index=0,
                    text="DocMind indexes local documents.",
                    distance=0.12,
                    metadata={"source_name": "note.txt"},
                )
            ]

    monkeypatch.setattr(retrieval, "LocalEmbeddingProvider", FakeLocalEmbeddingProvider)
    monkeypatch.setattr(retrieval, "ChromaVectorStore", FakeChromaVectorStore)
    client = TestClient(create_app())

    response = client.post(
        "/api/v1/retrieve",
        json={"question": "What is this?", "top_k": 3, "document_id": "doc-1"},
    )

    assert response.status_code == 200
    assert response.json()["match_count"] == 1
    assert response.json()["matches"][0]["chunk_id"] == "doc-1:0"


def test_retrieval_route_is_versioned() -> None:
    client = TestClient(create_app())

    response = client.post("/api/retrieve", json={"question": "What is this?"})

    assert response.status_code == 404
