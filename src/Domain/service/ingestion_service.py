from src.domain.entity.document import Document
from src.domain.entity.content import Content
from typing import List

class IngestionService:
    def ingest(self, document: Document) -> List[Content]:
        pass