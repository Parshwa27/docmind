## Purpose

Defines the backend application foundation for DocMind, including FastAPI startup, health checks, typed configuration, and local testability.

## Requirements

### Requirement: Backend exposes a FastAPI application
The backend SHALL expose a FastAPI application object that can be started locally with Uvicorn from the backend directory.

#### Scenario: Developer starts backend locally
- **WHEN** a developer runs the documented Uvicorn command from `backend`
- **THEN** the FastAPI application starts without import errors

### Requirement: Backend exposes health check endpoint
The backend SHALL provide a health check endpoint that returns application status and environment name without requiring external API credentials.

#### Scenario: Health check succeeds
- **WHEN** a client requests the health check endpoint
- **THEN** the backend returns a successful response containing healthy status information

### Requirement: Backend loads typed settings
The backend SHALL load typed settings from environment variables and `.env` values for app, chunking, local embedding, and Chroma vector store configuration.

#### Scenario: Settings are loaded from environment
- **WHEN** environment variables are present
- **THEN** the backend exposes typed settings values to service code

### Requirement: Backend tests run locally
The backend SHALL include local tests that run without live external AI, vector database, or cloud credentials.

#### Scenario: Developer runs tests
- **WHEN** a developer runs the documented pytest command
- **THEN** tests for local backend behavior complete without loading local models or writing to real vector-store state
