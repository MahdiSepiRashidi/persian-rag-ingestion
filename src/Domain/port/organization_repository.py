from abc import ABC, abstractmethod
from typing import List
class OrganizationRepository(ABC):
    @abstractmethod
    def add(self, organization_id: str) -> str:
        pass
    
    @abstractmethod
    def delete(self, organization_id: str) -> None:
        pass

    # @abstractmethod
    # def get(self, organization_id:str) -> str:
    #     pass

    @abstractmethod
    def get_all(self) -> List[str]:
        pass

    @abstractmethod
    def exists(self, organization_id: str) -> bool:
        pass