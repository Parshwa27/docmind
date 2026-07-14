from fastapi.testclient import TestClient

from app.api import ingestion
from app.main import create_app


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
