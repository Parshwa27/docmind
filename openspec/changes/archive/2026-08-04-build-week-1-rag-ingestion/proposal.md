## Why

DocMind needs a working Week 1 backend slice so the project can move from setup into a demonstrable RAG foundation. This change turns the setup specs into an app scaffold that can ingest a document locally, split it into source-aware chunks, and prepare those chunks for embedding/vector storage.

## What Changes

- Add a Python/FastAPI backend scaffold with application settings and health checks.
- Implement a local document ingestion path for text-like files and PDFs.
- Add deterministic text chunking with document/chunk metadata.
- Add provider boundaries for local embeddings and local Chroma vector storage.
- Add tests for configuration, chunking, and the ingestion service boundary.
- Document local backend setup and Week 1 run commands.
- Defer React UI, answer generation, Docker, deployment, and cloud storage adapters.

## Capabilities

### New Capabilities

- `backend-app-foundation`: FastAPI backend structure, settings, health endpoint, and local run workflow.
- `document-ingestion`: Local document ingestion, text extraction, metadata creation, and chunk preparation.
- `vector-indexing`: Local embedding provider and Chroma vector store boundaries for indexing chunks.

### Modified Capabilities

None.

## Impact

- Adds Python backend source files under `backend/app`.
- Uses the existing `backend/requirements.txt` dependency set.
- Uses `.env`/`.env.example` configuration for local embeddings, Chroma persistence, chunking, and app settings.
- Adds tests under `backend/tests`.
- Produces a Week 1 backend that can be extended to retrieval and local answer generation in follow-up changes.
