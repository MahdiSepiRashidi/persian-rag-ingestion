from src.domain.port.document_repository import DocumentRepository
from src.domain.entity.document import Object
from weaviate import WeaviateClient

class WeaviateDocumentRepository(DocumentRepository):
    def __init__(self, client: WeaviateClient, collection_name="Document"):
        self.client = client
        self.collection = self.client.collections.get(collection_name)
    
    def create(self, document: Object):
        id = self.collection.data.insert(properties=document.model_dump())
        return id
    
    def get_by_id(self, document_id: str):
        return self.collection.query.fetch_object_by_id(document_id)
    def update(self, document: Object):
        pass
    
    def delete(self, document_id: str):
        self.collection.data.delete_by_id(document_id)