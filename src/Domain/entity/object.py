from src.domain.base_domain_model import BaseDomainModel
from ..service.ingestion_service import IngestionService
from src.domain.value_object.document_status import DocumentStatus
from src.domain.value_object.object_type import ObjectType
from src.domain.entity.page import Page
import uuid
from pydantic import Field
class Object(BaseDomainModel):
    object_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str
    object_name:str
    object_type: ObjectType
    data: bytes
    length: int
    parent_object_id : str|None = None
    status: DocumentStatus = DocumentStatus.BYTES_LOADED
    

    def ingest(self, ingestion_service: IngestionService) -> list[Page]:
        return ingestion_service.ingest(self.data, self.object_type, self.object_id)

    