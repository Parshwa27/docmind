## ADDED Requirements

### Requirement: Embedding provider boundary is defined
The backend SHALL define an embedding provider boundary that accepts chunk text and returns vectors using the configured embedding model.

#### Scenario: Chunk text is embedded
- **WHEN** a chunk is passed to the embedding provider
- **THEN** the provider returns a vector associated with the configured embedding model

### Requirement: Pinecone vector store boundary is defined
The backend SHALL define a vector store boundary that can upsert chunk vectors and metadata into the configured Pinecone index.

#### Scenario: Chunk vector is upserted
- **WHEN** a chunk vector and metadata are passed to the vector store
- **THEN** the vector store writes an item keyed by the chunk identifier

### Requirement: External indexing failures are reported clearly
The backend SHALL convert OpenAI and Pinecone failures into clear application errors without exposing secret values.

#### Scenario: Pinecone indexing fails
- **WHEN** Pinecone returns an error during indexing
- **THEN** the backend reports the vector indexing stage as failed without including API keys

### Requirement: Indexing can be skipped in local tests
The backend SHALL allow tests to verify ingestion and chunk preparation without making live OpenAI or Pinecone calls.

#### Scenario: Tests use fake providers
- **WHEN** tests run for ingestion orchestration
- **THEN** fake embedding and vector store implementations can be used instead of external services
