# src/interfaces/api/upload.py
from fastapi import APIRouter, File, Form, UploadFile, Depends
from src.application.use_cases.ingest_document import IngestDocument
from src.application.dtos import UploadDocumentDTO


router = APIRouter()

@router.post("/upload")
async def upload_document(
    organization_id: str = Form(...),
    department: str | None = Form(None),
    file: UploadFile = File(...),
    #ingest_document: IngestDocument = Depends()
):
    # 1. Read file bytes
    file_content = await file.read()
    file_name = file.filename or "unknown"
    file_type = file.content_type or file_name.split(".")[-1]

    # 2. Build DTO
    dto = UploadDocumentDTO(
        organization_id=organization_id,
        department=department,
        file_content=file_content,
        file_name=file_name,
        file_type=file_type
    )

    # 3. Execute use case
    #ingest_document.execute(dto)

    return {"status": "ingested", "document_id": "temp_id"}  # temp