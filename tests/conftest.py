print(">>> conftest.py loaded")

import pytest
from weaviate import WeaviateClient
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.domain.entity.document import Document
from src.infrastructure.database.minio.client import get_minio_client
from src.infrastructure.database.weaviate.definitions import DOCUMENT_CLASS

# Import your repository
from src.infrastructure.database.weaviate.document_repository import WeaviateDocumentRepository
from src.infrastructure.database.minio.organization_repository import MinioOrganizationRepository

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
    
    collection_name = "test"
    if client.collections.exists(collection_name):
        client.collections.delete(collection_name)
    DOCUMENT_CLASS["class"] = collection_name
    
    client.collections.create_from_dict(DOCUMENT_CLASS)
    
    # Yield the client to the tests
    yield client
    
    # --- Teardown ---
    # Clean up the collection after all tests are done
    if client.collections.exists(collection_name):
        client.collections.delete(collection_name)
    client.close()

@pytest.fixture(scope="session")
def minio_client():
    return get_minio_client()

@pytest.fixture(scope="session")
def minio_organization_repository(minio_client):
    return MinioOrganizationRepository(minio_client)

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

@pytest.fixture(scope="function")
def weaviate_document_repository(weaviate_client: WeaviateClient):
    """
    A function-scoped fixture that provides a repository instance
    and ensures the 'Document' collection is empty before each test.
    """
    collection = weaviate_client.collections.get("test")
    
    # Clean up *before* the test
    #collection.data.delete_many(where=None) # v4 way to delete all

    # Provide the repository instance to the test
    repo = WeaviateDocumentRepository(weaviate_client, "test")
    yield repo
    
    # Clean up *after* the test
    weaviate_client.collections.delete("test")


