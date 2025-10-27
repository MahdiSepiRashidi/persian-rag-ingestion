from src.domain.port.document_repository import DocumentRepository
from src.domain.entity.text_chunk import TextChunk
from typing import List
from src.domain.service.embedder import Embedder

class RetrieveChunks:
    def __init__(self, repo: DocumentRepository, embedder: Embedder):
        self.repo = repo
        self.embedder = embedder
    
    def execute(self, organization_id: str, department: str | None, query: str) -> List[TextChunk]:
        query_embedding = self.embedder.query_embedder(query)
        return self.repo.get_relevant_chunks(organization_id, department, query_embedding)