from pathlib import Path

import pytest

from app.services.errors import UnsupportedDocumentError
from app.services.extractors import extract_text


def test_extract_text_file(tmp_path: Path) -> None:
    path = tmp_path / "note.txt"
    path.write_text("hello docmind", encoding="utf-8")

    assert extract_text(path) == "hello docmind"


def test_extract_markdown_file(tmp_path: Path) -> None:
    path = tmp_path / "note.md"
    path.write_text("# Title\n\nbody", encoding="utf-8")

    assert "body" in extract_text(path)


def test_rejects_unsupported_file(tmp_path: Path) -> None:
    path = tmp_path / "sheet.csv"
    path.write_text("a,b", encoding="utf-8")

    with pytest.raises(UnsupportedDocumentError):
        extract_text(path)
