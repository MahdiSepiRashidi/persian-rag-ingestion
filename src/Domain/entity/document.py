from typing import List

from pydantic import BaseModel
from ..service.ingestion_service import IngestionService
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

    def ingest(self, ingestion_service: IngestionService):
        ingestion_service.ingest(self.file_url, self.file_type)

    