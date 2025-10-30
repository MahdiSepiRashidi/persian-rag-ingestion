from abc import ABC, abstractmethod
from typing import BinaryIO
from src.domain.entity.content import Content
from typing import List

class ObjectContentRepository(ABC):
    @abstractmethod
    def create(self, organization_id: str, content_id: str, data:BinaryIO):
        pass
    
    @abstractmethod
    def delete(self, organization_id: str, content_id: str):
        pass

    def create_all(self, organization_id: str, content_list: List[Content]):
        pass    

    @abstractmethod
    def get_all(self, organization_id: str):
        pass