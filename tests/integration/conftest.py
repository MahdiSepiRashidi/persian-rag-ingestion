import io
from pathlib import Path

import pytest
from PIL import Image
from weaviate import WeaviateClient

from dependencies import get_ingestion_job_repo
from src.domain.entity.ingestion_job import IngestionJob
from src.domain.entity.object import Object
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType
from src.infrastructure.database.minio.client import get_minio_client
from src.infrastructure.database.minio.object_repository import MinioObjectRepository
from src.infrastructure.database.minio.organization_repository import (
    MinioOrganizationRepository,
)
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.infrastructure.database.weaviate.definitions import (
    INGESTION_JOB_DEFINITION,
    PAGE_DEFINITION,
)
from src.infrastructure.database.weaviate.weaviate_vector_page_repository import (
    WeaviateVectorPageRepository,
)

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
PDF_FIXTURE = STATIC_DIR / "example.jpg"


@pytest.fixture(scope="session")
def weaviate_client():
    """
    A session-scoped fixture to set up and tear down the Weaviate client
    and schema.
    """
    try:
        client = get_weaviate_client()
    except Exception as e:
        pytest.fail(f"Failed to connect to Weaviate: {e}")

    vector_content_collection_name = "page_test"
    ingestion_job_collection_name = "ingestion_job_test"

    if client.collections.exists(vector_content_collection_name):
        client.collections.delete(vector_content_collection_name)

    if client.collections.exists(ingestion_job_collection_name):
        client.collections.delete(ingestion_job_collection_name)

    PAGE_DEFINITION["name"] = vector_content_collection_name
    INGESTION_JOB_DEFINITION["name"] = ingestion_job_collection_name

    client.collections.create(**PAGE_DEFINITION)
    client.collections.create(**INGESTION_JOB_DEFINITION)

    yield client

    if client.collections.exists(vector_content_collection_name):
        client.collections.delete(vector_content_collection_name)

    if client.collections.exists(ingestion_job_collection_name):
        client.collections.delete(ingestion_job_collection_name)
    client.close()


@pytest.fixture(scope="session")
def minio_client():
    return get_minio_client()


@pytest.fixture(scope="session")
def minio_organization_repository(minio_client):
    return MinioOrganizationRepository(minio_client)


@pytest.fixture(scope="session")
def minio_object_repository(minio_client):
    return MinioObjectRepository(minio_client)


@pytest.fixture(scope="session")
def weaviate_ingestion_job_repository():
    return get_ingestion_job_repo("ingestion_job_test")


@pytest.fixture(scope="session")
def pdf_bytes() -> bytes:
    with Image.open(PDF_FIXTURE) as img:
        buffer = io.BytesIO()
        img.convert("RGB").save(buffer, format="PDF")
        return buffer.getvalue()


@pytest.fixture(scope="session")
def pdf_page(pdf_bytes: bytes):
    return Page(
        document_id="test",
        pagenum=1,
        object_type=ObjectType.PDF,
        data=pdf_bytes,
    )


@pytest.fixture(scope="session")
def weaviate_vector_page_repository(weaviate_client: WeaviateClient):
    repo = WeaviateVectorPageRepository(weaviate_client, "page_test")
    yield repo


@pytest.fixture(scope="session")
def persist_object_dto(pdf_bytes: bytes):
    return Object(
        object_id="test",
        organization_id="test",
        object_name="test",
        data=pdf_bytes,
        object_type=ObjectType.PDF,
        length=len(pdf_bytes),
    )


@pytest.fixture(scope="session")
def ingestion_job():
    return IngestionJob(object_id="test")
