from abc import ABC, abstractmethod
from typing import BinaryIO
from src.domain.entity.page import Page
from typing import List

class ObjectRepository(ABC):
    @abstractmethod
    def create(self, organization_id: str, object_id: str, data:BinaryIO):
        pass
    
    @abstractmethod
    def delete(self, organization_id: str, object_id: str):
        pass

    def create_all(self, organization_id: str, object_list: List[Page]):
        pass    

    @abstractmethod
    def get_all(self, organization_id: str):
        pass