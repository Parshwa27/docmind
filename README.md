# DocMind

RAG Q&A project built with a spec-driven development workflow.

## OpenSpec Workflow

```bash
npm install
npm run spec:list
npm run spec:validate
```

The active Week 1 implementation change is `build-week-1-rag-ingestion`.

## Backend Setup

Create and activate the Python environment:

```bash
python3 -m venv .docmind
source .docmind/bin/activate
python -m pip install -r backend/requirements.txt
```

Create local environment variables:

```bash
cp .env.example .env
```

Run the backend from the `backend` directory:

```bash
cd backend
uvicorn app.main:app --reload
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Swagger UI:

```text
http://127.0.0.1:8000/swagger-ui/index.html
```

Non-health API endpoints are versioned under `/api/v1` by default. Set
`API_VERSION` in `.env` when deploying a new endpoint version.

Ingest a local document without external indexing:

```bash
curl -F "file=@sample.txt" "http://127.0.0.1:8000/api/v1/ingest/documents"
```

Ingest and index locally with sentence-transformers plus Chroma:

```bash
curl -F "file=@sample.txt" "http://127.0.0.1:8000/api/v1/ingest/documents?index=true"
```

Retrieve matching chunks from indexed documents:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/retrieve" \
  -H "Content-Type: application/json" \
  -d '{"question":"What is this document about?","top_k":5}'
```

The first local indexed request may take longer because the embedding model needs
to be downloaded and cached. After that, indexing runs locally without OpenAI,
Pinecone, AWS, API quota, or per-request cost.

After the model is cached, set this for fully offline model loading:

```env
LOCAL_EMBEDDING_LOCAL_FILES_ONLY=true
```

## Backend Verification

```bash
cd backend
ruff check app tests
pytest
```
