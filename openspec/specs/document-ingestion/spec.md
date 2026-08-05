## Purpose

Defines how DocMind accepts supported local documents, extracts text, records source metadata, and prepares deterministic chunks for indexing.

## Requirements

### Requirement: Ingestion accepts supported local documents
The backend SHALL provide a service boundary that accepts supported local document files for ingestion.

#### Scenario: Text file is ingested
- **WHEN** a `.txt` or `.md` document is provided to the ingestion service
- **THEN** the service extracts text and records source metadata for the document

### Requirement: Ingestion extracts PDF text
The backend SHALL extract text from text-based PDF documents using the configured PDF parser.

#### Scenario: PDF with extractable text is ingested
- **WHEN** a text-based `.pdf` document is provided to the ingestion service
- **THEN** the service extracts non-empty text or returns a clear extraction error

### Requirement: Ingestion rejects unsupported file types
The backend SHALL reject unsupported file extensions with a clear validation error before chunking or indexing.

#### Scenario: Unsupported file is submitted
- **WHEN** a document with an unsupported extension is provided
- **THEN** ingestion fails with an unsupported file type error

### Requirement: Ingestion creates document metadata
The backend SHALL create document metadata containing a stable document identifier, source name, content type, and source path or source label.

#### Scenario: Metadata is created
- **WHEN** a supported document is accepted
- **THEN** metadata is available for every chunk produced from that document

### Requirement: Ingestion chunks extracted text deterministically
The backend SHALL split extracted text into deterministic chunks based on configured chunk size and overlap.

#### Scenario: Text is split into chunks
- **WHEN** extracted text exceeds the configured chunk size
- **THEN** the service returns ordered chunks with chunk IDs, chunk indexes, text, and source metadata
