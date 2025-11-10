from abc import ABC, abstractmethod
from ..entity.page import Page
from typing import List

class VectorRepository(ABC):
    @abstractmethod
    def create(self, page: Page) -> None:
        pass

    @abstractmethod
    def get_by_id(self, page_id: str) -> Page:  
        pass

    @abstractmethod
    def get_by_query(self, query: str) -> List[Page]:
        pass

    @abstractmethod
    def delete(self, page_id: str) -> None:
        pass

    def create_all(self, page_list: List[Page]):
        for c in page_list:
            self.create(c)