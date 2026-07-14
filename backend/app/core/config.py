from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "local"
    api_version: str = "v1"
    local_upload_dir: Path = Path("data/uploads")

    embedding_batch_size: int = Field(default=16, gt=0)
    local_embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    local_embedding_local_files_only: bool = False
    chroma_persist_dir: Path = Path("data/chroma")
    chroma_collection_name: str = "docmind"

    chunk_size: int = Field(default=1000, gt=0)
    chunk_overlap: int = Field(default=150, ge=0)

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    def validate_chunking(self) -> None:
        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("CHUNK_OVERLAP must be smaller than CHUNK_SIZE")

    def validate_api_version(self) -> None:
        version = self.api_version.strip("/")
        if not version:
            raise ValueError("API_VERSION must not be empty")

    @property
    def api_prefix(self) -> str:
        return f"/api/{self.api_version.strip('/')}"


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.validate_api_version()
    settings.validate_chunking()
    return settings
