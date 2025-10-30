from abc import ABC, abstractmethod

class OrganizationRepository(ABC):
    @abstractmethod
    def add_organization(self, organization_id: str) -> None:
        pass
    
    @abstractmethod
    def delete_organization(self, organization_id: str) -> None:
        pass