from numpy import empty
import pytest

# Assuming there's a MinIOOrganizationRepository class to test
from src.infrastructure.database.minio.organization_repository import MinioOrganizationRepository


def test_organization_repository(minio_organization_repository: MinioOrganizationRepository):
    """
    Test the creation of an organization in MinIO.
    """
    organization_id = "test"
    repo = minio_organization_repository
    # Create organization
    repo.add_organization(organization_id)
    bucket_list = repo.get_all()
    count_orgs = len(bucket_list)

    assert bucket_list is not None
    assert organization_id in [bucket.name for bucket in bucket_list]

    repo.delete_organization(organization_id)
    bucket_list = repo.get_all()
    assert len(bucket_list) == count_orgs - 1