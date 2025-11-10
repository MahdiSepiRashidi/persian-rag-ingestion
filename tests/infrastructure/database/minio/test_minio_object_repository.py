from io import BytesIO
from typing import BinaryIO
import pytest
from minio import Minio
from src.infrastructure.database.minio.object_repository import MinioObjectRepository

def test_create_object_success(minio_object_repository, minio_client, minio_organization_repository):
    bucket_name = "test-bucket"
    content_id = "content_id"
    with open("tests\static\pdf_page_example.pdf", "rb") as f:
        data = f.read()

    minio_organization_repository.add_organization(bucket_name)
    minio_object_repository.create(bucket_name, content_id,  "pdf", data)
    
    # Verify object exists
    objects = minio_object_repository.get_all(bucket_name)
    assert content_id == objects[0].object_name

    # Cleanup
    minio_object_repository.delete(bucket_name, content_id)
    objects = minio_object_repository.get_all(bucket_name)
    assert len(objects) == 0

    minio_organization_repository.delete_organization(bucket_name)
    assert not minio_client.bucket_exists(bucket_name)

