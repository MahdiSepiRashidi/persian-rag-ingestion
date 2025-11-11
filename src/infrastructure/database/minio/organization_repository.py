from src.domain.port.organization_repository import OrganizationRepository
from minio import Minio
import logging

class MinioOrganizationRepository(OrganizationRepository):
    def __init__(self, client: Minio):
        self.client = client
    
    def add_organization(self, organization_id: str) -> str:
        if self.client.bucket_exists(organization_id):
            logging.debug(f"Organization {organization_id} already exists")
            return organization_id
        
        self.client.make_bucket(organization_id)
        logging.info(f"Organization {organization_id} created")
        return organization_id
    
    def delete_organization(self, organization_id: str):
        if self.client.bucket_exists(organization_id):
            self.client.remove_bucket(organization_id)
            logging.info(f"Organization {organization_id} deleted")
        else:
            logging.debug(f"Organization {organization_id} does not exist")
        return

    def get_all(self):
        return self.client.list_buckets()