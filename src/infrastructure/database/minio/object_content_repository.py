from typing import BinaryIO
from src.domain.port.object_content_repository import ObjectContentRepository
from src.domain.entity.content import Content
from minio import Minio

class MinioObjectContentRepository(ObjectContentRepository):
    def __init__(self, client: Minio):
        self.client = client
    
    def create(self, organization_id:str, content_id: str, data:BinaryIO, length = -1) -> None:
        if not self.client.bucket_exists(organization_id):
            return Exception
        
        self.client.put_object(organization_id, content_id, data, length)
        return
    
    def delete(self, organization_id: str, content_id: str):
        if self.client.bucket_exists(organization_id):
            self.client.remove_object(organization_id, content_id)
        return

    def get_all(self, organization_id: str):
        return list(self.client.list_objects(organization_id))