from abc import ABC, abstractmethod
from ..entity.content import Content
from typing import List

class VectorContentRepository(ABC):
    @abstractmethod
    def create(self, organization_id: str, content: Content) -> None:
        pass

    @abstractmethod
    def get_by_id(self, organization_id:str, content_id: str) -> Content:
        pass

    @abstractmethod
    def get_by_query(self, organization_id:str, query: str) -> List[Content]:
        pass

    @abstractmethod
    def delete(self, organization_id:str, content_id: str) -> None:
        pass

    def create_all(self, content_list: List[Content]):
        for c in content_list:
            self.create(c)