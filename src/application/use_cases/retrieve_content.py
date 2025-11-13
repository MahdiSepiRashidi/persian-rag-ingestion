from src.domain.port.vector_repository import VectorRepository
from src.domain.entity.page import Page
from typing import List

class RetrieveContent:
    def __init__(self, repo: VectorRepository):
        self.repo = repo
    
    def execute(self, organization_id: str,  query: str) -> List[Page]:
        pages = self.repo.get_by_query(organization_id, query)
        return pages