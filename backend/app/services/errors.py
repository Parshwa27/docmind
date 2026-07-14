class DocMindError(Exception):
    """Base application error."""


class UnsupportedDocumentError(DocMindError):
    """Raised when a document type is not supported."""


class DocumentExtractionError(DocMindError):
    """Raised when text cannot be extracted from a supported document."""


class ExternalProviderError(DocMindError):
    """Raised when an external embedding or vector provider fails."""

    def __init__(self, stage: str, message: str) -> None:
        super().__init__(f"{stage} failed: {message}")
        self.stage = stage

