from pprint import pprint
import logging

from fastapi import APIRouter, File, Form, UploadFile, Depends, HTTPException
from src.application.use_cases.post_object import PostObject
from src.application.use_cases.delete_object import DeleteObject
from src.application.dtos import PostObjectResponse, DeleteObjectResponse
from src.domain.entity.object import Object
from dependencies import get_post_object, get_delete_object
from src.domain.exception import OrganizationNotFound
from src.domain.value_object.object_type import ObjectType


router = APIRouter()

@router.post("/object", response_model=PostObjectResponse)
async def post_object(
    organization_id: str = Form(...),
    file: UploadFile = File(...),
    post_object_uc: PostObject = Depends(get_post_object)
):
    object = Object(
        organization_id=organization_id,
        object_name=file.filename,
        data=await file.read(), 
        object_type=ObjectType(file.content_type),
        length=file.size
    )
    logging.debug(f"PRESENTATION: document fetched for persisting through api successfully:\n {pprint(object.model_dump(exclude={"data"}))}\n")

    response = post_object_uc.post(object)

    return response

@router.delete("/object/{organization_id}/{object_id}", response_model=DeleteObjectResponse)
async def delete_object(
    organization_id: str,
    object_id: str,
    delete_object: DeleteObject = Depends(get_delete_object)
):
    # 1. Execute use case
    try:
        response = delete_object.delete(organization_id, object_id)
    except OrganizationNotFound:
        raise HTTPException(
                    status_code=404, 
                    detail=f"Organization {organization_id} not found!"
                )
    return response

