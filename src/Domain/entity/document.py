from pydantic import BaseModel, ConfigDict
from ..service.ingestion_service import IngestionService
from pydantic import Field
import uuid
from datetime import datetime
from src.domain.value_object.document_status import DocumentStatus
from src.domain.value_object.object_type import ObjectType

class Document(BaseModel, use_enum_values=True):

    internal_id: str =str(uuid.uuid4())
    organization_id: str
    file_name: str
    file_type: ObjectType
    file_bytes: bytes
    object_id: str = None
    page_count: int | None = Field(default=None, gt=0, le=10)
    status: DocumentStatus = DocumentStatus.BYTES_LOADED.value

    created_at : datetime = Field(default_factory=datetime.now)

    def ingest(self, ingestion_service: IngestionService):
        return ingestion_service.ingest(self.file_bytes, self.file_type, self.internal_id)

    