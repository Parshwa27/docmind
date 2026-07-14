from pathlib import Path

from pypdf import PdfReader

from app.services.errors import DocumentExtractionError, UnsupportedDocumentError

SUPPORTED_EXTENSIONS = {".txt", ".md", ".pdf"}


def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise UnsupportedDocumentError(f"Unsupported file type: {suffix or 'unknown'}")

    if suffix in {".txt", ".md"}:
        return _extract_plain_text(path)
    if suffix == ".pdf":
        return _extract_pdf_text(path)

    raise UnsupportedDocumentError(f"Unsupported file type: {suffix}")


def _extract_plain_text(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise DocumentExtractionError("Document must be UTF-8 encoded text") from exc

    if not text.strip():
        raise DocumentExtractionError("Document did not contain extractable text")
    return text


def _extract_pdf_text(path: Path) -> str:
    try:
        reader = PdfReader(str(path))
        page_text = [page.extract_text() or "" for page in reader.pages]
    except Exception as exc:  # pypdf raises several parser-specific exceptions.
        raise DocumentExtractionError("Unable to parse PDF document") from exc

    text = "\n\n".join(part.strip() for part in page_text if part.strip())
    if not text:
        raise DocumentExtractionError("PDF did not contain extractable text")
    return text
