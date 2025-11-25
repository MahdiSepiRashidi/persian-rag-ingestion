print(">>> conftest.py loaded")

from src.domain.value_object.object_type import ObjectType
import pytest
from weaviate import WeaviateClient
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.domain.entity.object import Object
from src.domain.entity.page import Page
from src.domain.entity.ingestion_job import IngestionJob
from src.infrastructure.database.minio.client import get_minio_client
from src.infrastructure.database.weaviate.definitions import PAGE_DEFINITION, INGESTION_JOB_DEFINITION
from src.infrastructure.database.weaviate.weaviate_vector_page_repository import WeaviateVectorPageRepository
from src.infrastructure.database.minio.organization_repository import MinioOrganizationRepository
from src.infrastructure.database.minio.object_repository import MinioObjectRepository
from src.domain.dtos import Object
from dependencies import get_ingestion_job_repo
@pytest.fixture(scope="session")
def weaviate_client():
    """
    A session-scoped fixture to set up and tear down the Weaviate client 
    and schema.
    """
    # Connect to the Docker container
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

    col2 = client.collections.create(**PAGE_DEFINITION)
    col3 = client.collections.create(**INGESTION_JOB_DEFINITION)
    
    # Yield the client to the tests
    yield client
    
    # --- Teardown ---
    # Clean up the collection after all tests are done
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
    return get_ingestion_job_repo("IngestionJobTest")

@pytest.fixture(scope="session")
def Doc():
    document = Object(
        document_id="test",
        organization_id="test",
        object_id="test",
        object_type="test",
        file_url="test",
        page_count=1,
        content="This is a test document."
    )
    return document
@pytest.fixture(scope="session")
def pdf_page():
    with open("tests\static\output\pdf_page_2.pdf", "rb") as f:
        page_bytes = f.read()
    page = Page(
        document_id="test",
        pagenum=1,
        object_type = ObjectType.PDF,
        data=page_bytes,
    )
    return page


@pytest.fixture(scope="session")
def weaviate_vector_page_repository(weaviate_client: WeaviateClient):
    """
    A session-scoped fixture that provides a repository instance
    and ensures the 'Document' collection is empty before each test.
    """    
    # Provide the repository instance to the test
    repo = WeaviateVectorPageRepository(weaviate_client, "page_test")
    yield repo
@pytest.fixture(scope="session")
def persist_object_dto():
    with open("tests\static\pdf_page_example.pdf", "rb") as f:
        data = f.read()
    length = len(data)
    return Object(
        object_id="test",
        organization_id="test",
        object_name="test",
        data=data,
        object_type=ObjectType.PDF.value,
        length=length,
        parent_id="test2"
    )

@pytest.fixture(scope="session")
def ingestion_job():
    return IngestionJob(object_id="test")