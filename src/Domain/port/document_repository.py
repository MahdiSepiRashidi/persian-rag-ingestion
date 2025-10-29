from abc import ABC, abstractmethod
from typing import List
from ..entity.document import Document

class DocumentRepository(ABC):
    @abstractmethod
    def create(self, document: Document) -> None:
        pass

    @abstractmethod
    def get_by_id(self, document_id: str) -> Document:
        pass

    @abstractmethod
    def update(self, document: Document) -> None:
        pass

    @abstractmethod
    def delete(self, document_id: str) -> None:
        pass