from src.domain.port.organization_repository import OrganizationRepository
from minio import Minio

class MinioOrganizationRepository(OrganizationRepository):
    def __init__(self, client: Minio):
        self.client = client
    
    def add_organization(self, organization_id: str) -> None:
        if self.client.bucket_exists(organization_id):
            return
        
        self.client.make_bucket(organization_id)
        return
    
    def delete_organization(self, organization_id: str):
        if self.client.bucket_exists(organization_id):
            self.client.remove_bucket(organization_id)
        return

    def get_all(self):
        return self.client.list_buckets()