from pprint import pprint
import logging

from fastapi import APIRouter, File, Form, UploadFile, Depends
from src.application.use_cases.upload_object import UploadObject
from src.application.dtos import UploadObjectDTO
from src.application.dtos import UploadObjectResponse
from dependencies import get_upload_object
from src.domain.value_object.object_type import ObjectType


router = APIRouter()

@router.post("/upload", response_model=UploadObjectResponse)
async def upload_document(
    organization_id: str = Form(...),
    file: UploadFile = File(...),
    upload_object: UploadObject = Depends(get_upload_object)
):
    # 1. Read file bytes
    file_bytes = await file.read()
    object_name = file.filename or "unknown"
    object_type = file.content_type.split("/")[-1]
    object_size = file.size
    # 2. Build DTO
    upload_dto = UploadObjectDTO(
        organization_id=organization_id,
        object_name=object_name,
        data=file_bytes,
        object_type=ObjectType(object_type),
        length=object_size
    )
    logging.debug(f"PRESENTATION: document fetched for persisting through api successfully:\n {pprint(upload_dto.model_dump(exclude={"file_bytes"}))}\n")

    # 3. Execute use case
    
    response = upload_object.upload(upload_dto)

    return response
