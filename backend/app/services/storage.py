from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile


def safe_filename(filename: str) -> str:
    return Path(filename).name.replace("/", "_").replace("\\", "_")


async def persist_upload(upload: UploadFile, upload_dir: Path) -> tuple[str, Path]:
    upload_dir.mkdir(parents=True, exist_ok=True)
    document_id = uuid4().hex
    filename = safe_filename(upload.filename or "upload")
    destination = upload_dir / f"{document_id}_{filename}"
    content = await upload.read()
    destination.write_bytes(content)
    return document_id, destination
