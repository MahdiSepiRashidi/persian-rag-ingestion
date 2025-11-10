import logging
import io
from typing import List
from src.domain.port.object_repository import ObjectRepository
from minio import Minio
from src.domain.exception import OrganizationNotFound
from src.domain.entity.page import Page
from src.domain.value_object.page_status import PageStatus
from src.domain.value_object.file_type import FileType

class MinioObjectRepository(ObjectRepository):
    def __init__(self, client: Minio):
        self.client = client
    
    def create(self, organization_id:str, object_id: str, file_type: str, data:bytes) -> str:
        if not self.client.bucket_exists(organization_id):
            raise OrganizationNotFound(organization_id)
        length = len(data)
        binary_io_data = io.BytesIO(data)
        res = self.client.put_object(organization_id, object_id, binary_io_data, length, content_type="application/"+file_type)
        return res.object_name
    
    def create_all(self, organization_id: str, object_list: List[Page]) -> List[str]:
        object_id_list = []
        for page in object_list:
            page.object_id = self.create(organization_id, page.internal_id, page.page_bytes)
            object_id_list.append(page.object_id)
            page.status = PageStatus.OBJECT_PERSISTED
        return object_id_list

    def delete(self, organization_id: str, object_id: str):
        if self.client.bucket_exists(organization_id):
            self.client.remove_object(organization_id, object_id)
        else:
            logging.warning(f"Organization {organization_id} not found to delete...")
        return

    def get_all(self, organization_id: str):
        if not self.client.bucket_exists(organization_id):
            raise OrganizationNotFound(organization_id)
        return list(self.client.list_objects(organization_id))