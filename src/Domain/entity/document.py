from typing import List

from pydantic import BaseModel
from ..service.ingestion_service import IngestionService
from ..value_object.document_status import DocumentStatus
from .page import Page
from pydantic import Field
import uuid
from datetime import datetime

class Document(BaseModel):
    internal_id: str =str(uuid.uuid4())
    document_id: str
    organization_id: str
    file_name: str
    file_type: str
    file_url: str
    page_count: int = Field(..., gt=0, le=10)

    created_at : datetime = Field(default_factory=datetime.now)
    #status: DocumentStatus

    #file_size: int = Field(...,deafult=None, gt=0, le=20000000)
    #page_list: List[Page] = []

    def ingest(self, ingestion_service: IngestionService):
        pass

    def preprocessed(self):
        self.status = DocumentStatus.PREPROCESSED
    
    def processed(self):
        self.status = DocumentStatus.PREPROCESSED
    
    def add_pages(pages: List[Page]):
        self.page_list = pages

    