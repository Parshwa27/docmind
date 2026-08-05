## Context

DocMind already has an OpenSpec setup change and a dependency file for a Python backend. This change starts the Week 1 application build by creating a small but real FastAPI backend that can support the first RAG milestone: ingest a document, extract text, chunk it with metadata, and define clear boundaries for local embeddings and Chroma indexing.

The current machine has a working Homebrew Python 3.13 environment and a local `.docmind` virtual environment. This change intentionally avoids paid external AI/vector services by using `sentence-transformers` for embeddings and Chroma for local persistent vector storage.

## Goals / Non-Goals

**Goals:**

- Create a conventional `backend/app` FastAPI structure.
- Load application settings from environment variables using Pydantic settings.
- Provide a health endpoint for local verification.
- Support local document ingestion for initial demo files.
- Extract text from `.txt`, `.md`, and `.pdf` files.
- Split extracted text into deterministic chunks with document metadata.
- Define local embedding and Chroma indexing service boundaries.
- Add tests that prove the local pieces work without external credentials.

**Non-Goals:**

- Build the React frontend.
- Generate final GPT answers with citations.
- Require live external AI or vector database calls in unit tests.
- Complete cloud upload or deployment.
- Build Docker or EC2 infrastructure.

## Decisions

1. Use a package-style FastAPI app under `backend/app`.

   Rationale: This keeps API routes, services, models, and settings separate from tests. Alternative considered: a single `main.py`, but that would become messy as ingestion, retrieval, and answer generation grow.

2. Use Pydantic Settings for configuration.

   Rationale: Environment-backed settings are explicit, typed, and easy to validate. Alternative considered: reading `os.environ` directly in service code, but that spreads configuration concerns across the app.

3. Make local ingestion the first storage path.

   Rationale: It lets Week 1 progress without cloud credentials. The ingestion service still retains source metadata so cloud storage can be added later without changing chunk contracts.

4. Persist local uploads during development.

   Rationale: Keeping local uploaded files under a backend-controlled data directory makes debugging and repeat testing easier. Alternative considered: transient request-only files, but that would make it harder to inspect failed ingestion runs.

5. Put indexing behind an API endpoint first.

   Rationale: The Week 1 proof-of-work should exercise the same surface the future UI will call. Alternative considered: a manual indexing script first, but that would delay the API contract and duplicate orchestration logic.

6. Keep embedding and vector store integrations behind adapters.

   Rationale: Unit tests can validate chunking and orchestration without loading large local models or touching Chroma, while adapters can be integration-tested separately.

7. Store chunk metadata alongside chunk text.

   Rationale: Retrieval and answer generation need source references. Chunks must carry document ID, source name, chunk index, and content type so citations can be built later.

8. Exclude `.docx` from the first ingestion implementation.

   Rationale: PDF and text/Markdown are enough for the first working RAG path. Alternative considered: include `.docx` immediately, but that adds parsing surface before the core ingestion/indexing flow is proven.

## Risks / Trade-offs

- Local embedding model may need a first-run download -> Mitigation: document the initial cache step and support `LOCAL_EMBEDDING_LOCAL_FILES_ONLY=true` after caching.
- PDF extraction quality varies by document -> Mitigation: start with text-based PDFs and return explicit extraction errors for unsupported/empty content.
- Chunking parameters affect retrieval quality -> Mitigation: expose chunk size and overlap in settings and test deterministic behavior.
- Local vector data can grow over time -> Mitigation: persist Chroma under ignored `backend/data/` so it can be reset locally without affecting Git history.

## Migration Plan

1. Add backend source and test files under `backend/`.
2. Keep the app runnable locally with `uvicorn app.main:app --reload` from the `backend` directory.
3. Add tests for settings, health route, text extraction, and chunking.
4. Add local embedding and Chroma vector store adapters.
5. Validate that the backend starts and tests pass locally.

## Open Questions

None for the Week 1 implementation slice.
