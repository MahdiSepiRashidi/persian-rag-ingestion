from abc import ABC, abstractmethod
from typing import List

from ..entity.page import Page


class VectorRepository(ABC):
    @abstractmethod
    def create(self, page: Page, organization_id: str) -> None:
        pass

    @abstractmethod
    def get_by_id(self, page_id: str, organization_id: str) -> Page:
        pass

    @abstractmethod
    def get_by_query(
        self,
        organization_id: str,
        query: str,
    ) -> List[Page]:
        pass

    @abstractmethod
    def delete(self, page_id: str, organization_id: str) -> None:
        pass

    @abstractmethod
    def delete_by_parent_id(self, parent_id: str, organization_id: str):
        pass

    def create_all(self, page_list: List[Page], organization_id: str):
        for c in page_list:
            self.create(c, organization_id)
