import pytest

from src.infrastructure.database.minio.organization_repository import (
    MinioOrganizationRepository,
)

pytestmark = pytest.mark.integration


def test_organization_repository(minio_organization_repository: MinioOrganizationRepository):
    organization_id = "test"
    repo = minio_organization_repository
    repo.add(organization_id)
    bucket_list = repo.get_all()
    count_orgs = len(bucket_list)

    assert bucket_list is not None
    assert organization_id in [bucket.name for bucket in bucket_list]

    repo.delete(organization_id)
    bucket_list = repo.get_all()
    assert len(bucket_list) == count_orgs - 1
