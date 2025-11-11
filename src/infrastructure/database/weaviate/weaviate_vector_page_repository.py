from src.domain.port.vector_repository import VectorRepository
from src.domain.entity.page import Page
from src.domain.value_object.page_status import PageStatus
from weaviate import WeaviateClient
from typing import List

class WeaviateVectorPageRepository(VectorRepository):
    def __init__(self, client: WeaviateClient, collection_name="Page"):
        self.client = client
        self.collection = self.client.collections.get(collection_name)
    
    def create(self, page:Page):
        id = self.collection.data.insert(properties=page.model_dump(exclude="page_bytes"))
        return id
    
    def create_all(self, page_list: List[Page]):
        for page in page_list:
            self.create(page)
    
    def get_by_id(self, page_id: str):
        return self.collection.query.fetch_object_by_id(page_id)
    
    def get_by_query(self, query: str) -> List[Page]:
        obj = self.collection.query.near_text(query=query, limit=1).objects
        return obj
    def update(self, page: Page):
        pass
    
    def delete(self, page_id: str):
        self.collection.data.delete_by_id(page_id)