from src.domain.factory.page_extractor_factory import PageExtractorFactory
from src.domain.entity.content import Content
from typing import List

class IngestionService:
    def __init__(self, page_extractor_factory: PageExtractorFactory):
        self.page_extractor_factory = page_extractor_factory
    def ingest(self, document_url: str, file_type: str) -> List[Content]:
        page_extractor = self.page_extractor_factory.create(file_type)
        page_extractor.extract(document_url)