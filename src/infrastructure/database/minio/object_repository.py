import logging
import io
from typing import List
from src.domain.port.object_repository import ObjectRepository
from minio import Minio
from minio.error import S3Error
from src.domain.exception import OrganizationNotFound, ObjectNotFound
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus
from src.domain.dtos import Object
from src.domain.entity.object import Object



class MinioObjectRepository(ObjectRepository):
    def __init__(self, client: Minio):
        self.client = client

    def create(self, dto: Object) -> str:
        if not self.client.bucket_exists(dto.organization_id):
            raise OrganizationNotFound(dto.organization_id)
        binary_io_data = io.BytesIO(dto.data)
        res = self.client.put_object(dto.organization_id, dto.object_id, binary_io_data, dto.length, content_type=dto.object_type.value,
                                     metadata={"obj_name": dto.object_name, "parent_object_id": dto.parent_object_id})
        return res.object_name

    def create_all(self, organization_id: str, object_list: List[Page]) -> List[str]:
        object_id_list = []
        for page in object_list:
            page.object_id = self.create(
                organization_id, page.object_id, page.data)
            object_id_list.append(page.object_id)
            page.status = PageStatus.OBJECT_PERSISTED
        return object_id_list

    def delete(self, organization_id: str, object_id: str):
        if self.client.bucket_exists(organization_id):
            child_objects = self.get_all(organization_id)
            for child_object in child_objects:
                stat = self.client.stat_object(organization_id, child_object.object_name)
                if stat.metadata["x-amz-meta-parent_object_id"] == None:
                    return
                if stat.metadata["x-amz-meta-parent_object_id"] == object_id:
                    self.client.remove_object(organization_id, child_object.object_name)
            self.client.remove_object(organization_id, object_id)
        else:
            logging.warning(
                f"Organization {organization_id} not found to delete...")
        


    def get_all(self, organization_id: str):
        if not self.client.bucket_exists(organization_id):
            raise OrganizationNotFound(organization_id)
        return list(self.client.list_objects(organization_id))
    
    def get_presigned_url(self, organization_id: str, object_id: str):
        if not self.client.bucket_exists(organization_id):
            raise OrganizationNotFound(organization_id)
        return self.client.presigned_get_object(organization_id, object_id)
    
    def get_document(self, organization_id: str, object_id: str) -> Object:
        if not self.client.bucket_exists(organization_id):
            raise OrganizationNotFound(organization_id)
        try:
            obj = self.client.get_object(organization_id, object_id)
        except S3Error as e:
            raise ObjectNotFound(organization_id, object_id)
        metadata = self.client.stat_object(organization_id, object_id).metadata
        return Object(
            organization_id=organization_id,
            object_id=object_id,
            object_name=metadata["x-amz-meta-obj_name"],
            object_type=ObjectType(metadata["content-type"]),
            data=obj.data,
            length = metadata["Content-Length"]

            
        )
    
    def get_object_by_id(self, organization_id: str, object_id: str) -> bytes:
        if not self.client.bucket_exists(organization_id):
            raise OrganizationNotFound(organization_id)
        try:
            obj = self.client.get_object(organization_id, object_id)
        except S3Error as e:
            raise ObjectNotFound(organization_id, object_id)
        return obj.data
