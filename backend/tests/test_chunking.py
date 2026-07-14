from app.models.documents import DocumentMetadata
from app.services.chunking import chunk_text


def test_chunk_text_adds_metadata_and_overlap() -> None:
    document = DocumentMetadata(
        document_id="doc-1",
        source_name="example.txt",
        content_type="text/plain",
        source_path="/tmp/example.txt",
    )

    chunks = chunk_text(
        text="abcdefghijklmnopqrstuvwxyz",
        document=document,
        chunk_size=10,
        chunk_overlap=2,
    )

    assert [chunk.text for chunk in chunks] == ["abcdefghij", "ijklmnopqr", "qrstuvwxyz"]
    assert chunks[0].chunk_id == "doc-1:0"
    assert chunks[1].metadata["source_name"] == "example.txt"
