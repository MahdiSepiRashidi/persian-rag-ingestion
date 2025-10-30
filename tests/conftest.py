print(">>> conftest.py loaded")

import pytest
from weaviate import WeaviateClient
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.domain.entity.document import Document
from src.infrastructure.database.minio.client import get_minio_client
from src.infrastructure.database.weaviate.definitions import DOCUMENT_DEFINITION, CONTENT_DEFINITION

# Import your repository
from src.infrastructure.database.weaviate.document_repository import WeaviateDocumentRepository
from src.infrastructure.database.weaviate.weaviate_content_repository import WeaviateContentRepository
from src.infrastructure.database.minio.organization_repository import MinioOrganizationRepository
from src.infrastructure.database.minio.object_content_repository import MinioObjectContentRepository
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
    
    document_collection_name = "test"
    vector_content_collection_name = "content_test"
    if client.collections.exists(document_collection_name):
        client.collections.delete(document_collection_name)
    if client.collections.exists(vector_content_collection_name):
        client.collections.delete(vector_content_collection_name)
    DOCUMENT_DEFINITION["name"] = document_collection_name
    CONTENT_DEFINITION["name"] = vector_content_collection_name
    
    col1 = client.collections.create(**DOCUMENT_DEFINITION)
    col2 = client.collections.create(**CONTENT_DEFINITION)
    
    # Yield the client to the tests
    yield client
    
    # --- Teardown ---
    # Clean up the collection after all tests are done
    if client.collections.exists(document_collection_name):
        client.collections.delete(document_collection_name)
    if client.collections.exists(vector_content_collection_name):
        client.collections.delete(vector_content_collection_name)
    client.close()

@pytest.fixture(scope="session")
def minio_client():
    return get_minio_client()

@pytest.fixture(scope="session")
def minio_organization_repository(minio_client):
    return MinioOrganizationRepository(minio_client)

@pytest.fixture(scope="session")
def minio_object_content_repository(minio_client):
    return MinioObjectContentRepository(minio_client)

@pytest.fixture(scope="session")
def Doc():
    document = Document(
        document_id="test",
        organization_id="test",
        file_name="test",
        file_type="test",
        file_url="test",
        page_count=1,
        content="This is a test document."
    )
    return document

@pytest.fixture(scope="session")
def weaviate_document_repository(weaviate_client: WeaviateClient):
    """
    A session-scoped fixture that provides a repository instance
    and ensures the 'Document' collection is empty before each test.
    """    
    # Provide the repository instance to the test
    repo = WeaviateDocumentRepository(weaviate_client, "test")
    yield repo

@pytest.fixture(scope="session")
def weaviate_vector_content_repository(weaviate_client: WeaviateClient):
    """
    A session-scoped fixture that provides a repository instance
    and ensures the 'Document' collection is empty before each test.
    """    
    # Provide the repository instance to the test
    repo = WeaviateContentRepository(weaviate_client, "content_test")
    yield repo
