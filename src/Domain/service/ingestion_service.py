from src.domain.factory.page_service_factory import PageServiceFactory
from src.domain.entity.page import Page
from typing import List
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus
from src.domain.exception import PageSummarizationFailed

class IngestionService:
    def __init__(self, page_service_factory: PageServiceFactory):
        self.page_service_factory = page_service_factory
    def ingest(self, file_bytes: bytes, file_type: ObjectType, document_id:str) -> List[Page]:
        page_service = self.page_service_factory.create(ObjectType(file_type))
        pages = page_service.extract(file_bytes, document_id)
        for page in pages:
            page = page_service.summarize(page)
            if page.summary:
                page.summary_created()
            else:
                raise PageSummarizationFailed(page.internal_id)
        return pages