## Purpose

Defines local vector indexing behavior for DocMind using a local embedding provider and persistent Chroma vector storage.

## Requirements

### Requirement: Local embedding provider boundary is defined
The backend SHALL define an embedding provider boundary that accepts chunk text and returns vectors using the configured local embedding model.

#### Scenario: Chunk text is embedded
- **WHEN** a chunk is passed to the embedding provider
- **THEN** the provider returns a vector associated with the configured embedding model

### Requirement: Chroma vector store boundary is defined
The backend SHALL define a vector store boundary that can upsert chunk vectors and metadata into the configured local Chroma collection.

#### Scenario: Chunk vector is upserted
- **WHEN** a chunk vector and metadata are passed to the Chroma vector store
- **THEN** the vector store writes an item keyed by the chunk identifier

### Requirement: Local indexing failures are reported clearly
The backend SHALL convert local embedding and Chroma failures into clear application errors without exposing local filesystem internals unnecessarily.

#### Scenario: Chroma indexing fails
- **WHEN** Chroma returns an error during indexing
- **THEN** the backend reports the vector indexing stage as failed without exposing unnecessary local filesystem details

### Requirement: Indexing can be skipped in local tests
The backend SHALL allow tests to verify ingestion and chunk preparation without loading the local embedding model or writing to a real Chroma collection.

#### Scenario: Tests use fake providers
- **WHEN** tests run for ingestion orchestration
- **THEN** fake embedding and vector store implementations can be used instead of local model and Chroma adapters
