## Context

DocMind already has an OpenSpec setup change and a dependency file for a Python backend. This change starts the Week 1 application build by creating a small but real FastAPI backend that can support the first RAG milestone: ingest a document, extract text, chunk it with metadata, and define clear boundaries for embeddings and Pinecone indexing.

The current machine has a working Homebrew Python 3.13 environment and a local `.docmind` virtual environment. AWS CLI remains a separate concern because the Homebrew `awscli` formula is tied to the broken Python 3.14 package, so this change treats S3 as a later adapter and keeps local ingestion first.

## Goals / Non-Goals

**Goals:**

- Create a conventional `backend/app` FastAPI structure.
- Load application settings from environment variables using Pydantic settings.
- Provide a health endpoint for local verification.
- Support local document ingestion for initial demo files.
- Extract text from `.txt`, `.md`, and `.pdf` files.
- Split extracted text into deterministic chunks with document metadata.
- Define OpenAI embedding and Pinecone indexing service boundaries.
- Add tests that prove the local pieces work without external credentials.

**Non-Goals:**

- Build the React frontend.
- Generate final GPT answers with citations.
- Require live OpenAI or Pinecone calls in unit tests.
- Complete S3 upload or AWS deployment.
- Build Docker or EC2 infrastructure.

## Decisions

1. Use a package-style FastAPI app under `backend/app`.

   Rationale: This keeps API routes, services, models, and settings separate from tests. Alternative considered: a single `main.py`, but that would become messy as ingestion, retrieval, and answer generation grow.

2. Use Pydantic Settings for configuration.

   Rationale: Environment-backed settings are explicit, typed, and easy to validate. Alternative considered: reading `os.environ` directly in service code, but that spreads configuration concerns across the app.

3. Make local ingestion the first storage path.

   Rationale: It lets Week 1 progress without AWS CLI or S3 credentials. The ingestion service will still retain source metadata so S3 can be added later without changing chunk contracts.

4. Persist local uploads during development.

   Rationale: Keeping local uploaded files under a backend-controlled data directory makes debugging and repeat testing easier. Alternative considered: transient request-only files, but that would make it harder to inspect failed ingestion runs.

5. Put indexing behind an API endpoint first.

   Rationale: The Week 1 proof-of-work should exercise the same surface the future UI will call. Alternative considered: a manual indexing script first, but that would delay the API contract and duplicate orchestration logic.

6. Keep embedding and vector store integrations behind adapters.

   Rationale: Unit tests can validate chunking and orchestration without paid external calls, while adapters can be integration-tested separately once credentials exist.

7. Store chunk metadata alongside chunk text.

   Rationale: Retrieval and answer generation need source references. Chunks must carry document ID, source name, chunk index, and content type so citations can be built later.

8. Exclude `.docx` from the first ingestion implementation.

   Rationale: PDF and text/Markdown are enough for the first working RAG path. Alternative considered: include `.docx` immediately, but that adds parsing surface before the core ingestion/indexing flow is proven.

## Risks / Trade-offs

- External provider credentials may be missing -> Mitigation: tests cover local logic and adapters fail with clear configuration errors.
- PDF extraction quality varies by document -> Mitigation: start with text-based PDFs and return explicit extraction errors for unsupported/empty content.
- Chunking parameters affect retrieval quality -> Mitigation: expose chunk size and overlap in settings and test deterministic behavior.
- Python 3.14 remains broken for some Homebrew tools -> Mitigation: document and use Python 3.13 for local development until Homebrew/CLT is repaired.

## Migration Plan

1. Add backend source and test files under `backend/`.
2. Keep the app runnable locally with `uvicorn app.main:app --reload` from the `backend` directory.
3. Add tests for settings, health route, text extraction, and chunking.
4. Add adapter stubs for OpenAI and Pinecone that can be wired to credentials in a follow-up slice.
5. Validate that the backend starts and tests pass locally.

## Open Questions

None for the Week 1 implementation slice.
