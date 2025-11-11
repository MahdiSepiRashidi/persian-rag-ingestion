# src/interfaces/api/upload.py
from fastapi import APIRouter, File, Form, UploadFile, Depends
from src.application.use_cases.ingest_document import IngestDocument
from src.application.dtos import UploadDocumentDTO
from dependencies import get_ingest_document
from src.domain.value_object.object_type import ObjectType
import logging
from pprint import pprint

router = APIRouter()

@router.post("/ingest")
async def upload_document(
    organization_id: str = Form(...),
    file: UploadFile = File(...),
    ingest_document: IngestDocument = Depends(get_ingest_document)
):
    # 1. Read file bytes
    file_bytes = await file.read()
    file_name = file.filename or "unknown"
    file_type = file.content_type.split("/")[-1]
    file_size = file.size
    # 2. Build DTO
    dto = UploadDocumentDTO(
        organization_id=organization_id,
        file_bytes=file_bytes,
        file_name=file_name,
        file_type=ObjectType(file_type)
    )
    logging.debug(f"file fetched through api successfully:\n {pprint(dto.model_dump(exclude={"file_bytes"}))}\n")

    # 3. Execute use case
    ingest_document.execute(dto)

    return {"status": "ingested", "document_id": "temp_id"}  # temp