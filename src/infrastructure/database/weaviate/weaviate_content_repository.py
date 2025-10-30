from src.domain.port.vector_content_repository import VectorContentRepository
from src.domain.entity.content import Content
from weaviate import WeaviateClient
from typing import List

class WeaviateContentRepository(VectorContentRepository):
    def __init__(self, client: WeaviateClient, collection_name="Content"):
        self.client = client
        self.collection = self.client.collections.get(collection_name)
    
    def create(self, content:Content):
        id = self.collection.data.insert(properties=content.model_dump())
        return id
    
    def get_by_id(self, content_id: str):
        return self.collection.query.fetch_object_by_id(content_id)
    
    def get_by_query(self, query: str) -> List[Content]:
        return self.collection.query.near_text(query=query, limit=1).objects
    def update(self, content: Content):
        pass
    
    def delete(self, content_id: str):
        self.collection.data.delete_by_id(content_id)