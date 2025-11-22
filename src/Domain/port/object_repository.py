from abc import ABC, abstractmethod
from src.domain.entity.page import Page
from typing import List
from src.domain.entity.object import Object
class ObjectRepository(ABC):
    @abstractmethod
    def create(self, object: Object) -> str:
        pass
    
    @abstractmethod
    def delete(self, organization_id: str, object_id: str):
        pass

    def create_all(self, organization_id: str, object_list: List[Page]):
        pass    

    @abstractmethod
    def get_all(self, organization_id: str):
        pass

    @abstractmethod
    def get_presigned_url(self, organization_id: str, object_id: str):
        pass

    @abstractmethod
    def get_document(self, organization_id: str, object_id: str) -> Object:
        pass

    @abstractmethod
    def get_object_by_id(self, organization_id: str, object_id: str) -> bytes:
        pass