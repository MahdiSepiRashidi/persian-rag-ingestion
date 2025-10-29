import pytest
import time

# Import your real Document entity
from src.domain.entity.document import Document 
from src.infrastructure.database.weaviate.document_repository import WeaviateDocumentRepository
from weaviate import WeaviateClient
from weaviate.classes.query import Filter

# A 'marker' to label this as an integration test (optional, but good practice)
@pytest.mark.integration
def test_create_and_delete(weaviate_document_repository: WeaviateDocumentRepository, weaviate_client: WeaviateClient, Doc: Document):
    """
    Tests that a document can be created and then deleted.
    """
    # We need the raw client (from the fixture) to perform checks
    # outside of the repository's methods.
    collection = weaviate_client.collections.get("test")

    # --- 1. ARRANGE & ACT (CREATE) ---
    
    # Assuming your Document class is a Pydantic model or similar    
    # Call the method we are testing
    id = weaviate_document_repository.create(Doc)

    # Weaviate batching can have a small indexing delay.
    # For a robust test, we wait a moment.
    time.sleep(1)

    # --- 2. ASSERT (VERIFY CREATE) ---
    
    # We can't trust our repository's 'get' method (it might not exist).
    # We must query Weaviate directly to verify.
    # We'll use a keyword search to find the document.
    response = collection.query.fetch_object_by_id(id)
    
    assert response is not None
    assert response.properties["document_id"] == Doc.document_id

    # Give a moment for the delete to process
    time.sleep(1)

    # --- 4. ASSERT (VERIFY DELETE) ---
    collection.data.delete_by_id(id)
    # The most direct way to check: try to fetch it by its ID
    deleted_object = collection.query.fetch_object_by_id(id)
    assert deleted_object is None