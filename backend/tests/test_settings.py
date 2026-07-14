from app.core.config import Settings


def test_settings_load_chunk_values() -> None:
    settings = Settings(chunk_size=300, chunk_overlap=30)

    assert settings.chunk_size == 300
    assert settings.chunk_overlap == 30
    settings.validate_chunking()
