# src/interfaces/api/upload.py
from fastapi import APIRouter, File, Form, UploadFile, Depends, HTTPException
from minio.objectlockconfig import ObjectLockConfig
from src.application.use_cases.ingest_document import IngestDocument
from src.application.dtos import IngestObjectDTO, IngestObjectResponse
from dependencies import get_ingest_document
import logging
from pprint import pprint
from src.domain.exception import ObjectNotFound, OrganizationNotFound

router = APIRouter()

@router.post("/ingest", response_model=IngestObjectResponse)
async def upload_document(
    organization_id: str = Form(...),
    object_id: str = Form(...),
    ingest_document: IngestDocument = Depends(get_ingest_document)
):
    # 2. Build DTO
    dto = IngestObjectDTO(
        organization_id=organization_id,
        object_id=object_id,
    )
    logging.debug(f"file fetched through api successfully:\n {pprint(dto.model_dump(exclude={"file_bytes"}))}\n")

    # 3. Execute use case
    try:
        response = ingest_document.execute(dto)
    except ObjectNotFound as e:
        raise HTTPException(status_code=404, detail=f"Object not found. id: {dto.object_id}")
    except OrganizationNotFound as e:
        raise HTTPException(status_code=404, detail=f"Organization not found. id: {dto.organization_id}")


    return response