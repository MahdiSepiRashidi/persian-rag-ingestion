import pytest

from src.domain.entity.object import Object
from src.infrastructure.database.minio.object_repository import MinioObjectRepository
from src.infrastructure.database.minio.organization_repository import (
    MinioOrganizationRepository,
)

pytestmark = pytest.mark.integration


def test_create_object_success(
    minio_object_repository: MinioObjectRepository,
    minio_client,
    minio_organization_repository: MinioOrganizationRepository,
    persist_object_dto: Object,
):
    minio_organization_repository.add(persist_object_dto.organization_id)
    minio_object_repository.create(persist_object_dto)

    objects = minio_object_repository.get_all(persist_object_dto.organization_id)
    assert persist_object_dto.object_id == objects[0].object_name

    minio_object_repository.delete(persist_object_dto.organization_id, persist_object_dto.object_id)
    objects = minio_object_repository.get_all(persist_object_dto.organization_id)
    assert len(objects) == 0

    minio_organization_repository.delete(persist_object_dto.organization_id)
    assert not minio_client.bucket_exists(persist_object_dto.organization_id)


def test_get_document_success(
    minio_object_repository: MinioObjectRepository,
    minio_organization_repository: MinioOrganizationRepository,
    persist_object_dto: Object,
):
    minio_organization_repository.add(persist_object_dto.organization_id)
    minio_object_repository.create(persist_object_dto)
    document = minio_object_repository.get_document(
        persist_object_dto.organization_id, persist_object_dto.object_id
    )
    assert document.object_id == persist_object_dto.object_id
    assert document.object_type == persist_object_dto.object_type
    assert document.data == persist_object_dto.data

    minio_object_repository.delete(persist_object_dto.organization_id, persist_object_dto.object_id)
    minio_organization_repository.delete(persist_object_dto.organization_id)
