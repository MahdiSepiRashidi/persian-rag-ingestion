from abc import ABC, abstractmethod
from ..entity.content import Content
from typing import List

class VectorContentRepository(ABC):
    @abstractmethod
    def create(self, content: Content) -> None:
        pass

    @abstractmethod
    def get_by_id(self, content_id: str) -> Content:
        pass

    @abstractmethod
    def get_by_query(self, query: str) -> List[Content]:
        pass

    @abstractmethod
    def delete(self, content_id: str) -> None:
        pass

    def create_all(self, content_list: List[Content]):
        for c in content_list:
            self.create(c)