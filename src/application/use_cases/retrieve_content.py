from src.domain.port.vector_content_repository import VectorContentRepository
from src.domain.entity.content import Content
from typing import List

class RetrieveContent:
    def __init__(self, repo: VectorContentRepository):
        self.repo = repo
    
    def execute(self, organization_id: str,  query: str) -> List[Content]:
        return self.repo.get_by_query(organization_id, query)