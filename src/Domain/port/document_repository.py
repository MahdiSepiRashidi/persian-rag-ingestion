from abc import ABC, abstractmethod
from ..entity.document import Object

class DocumentRepository(ABC):
    @abstractmethod
    def create(self, document: Object) -> None:
        pass

    @abstractmethod
    def get_by_id(self, document_id: str) -> Object:
        pass

    @abstractmethod
    def update(self, document: Object) -> None:
        pass

    @abstractmethod
    def delete(self, document_id: str) -> None:
        pass