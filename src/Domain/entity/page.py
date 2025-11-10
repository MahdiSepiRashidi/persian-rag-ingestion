from pydantic import BaseModel, ConfigDict
from datetime import datetime
import uuid
from src.domain.value_object.file_type import FileType
from src.domain.value_object.page_status import PageStatus
from pydantic import Field
class Page(BaseModel, use_enum_values=True):
    internal_id: str =str(uuid.uuid4())
    document_id: str
    pagenum: int
    file_type: FileType
    page_bytes: bytes | None
    
    summary: str = None
    object_id: str = None
    status: PageStatus = Field(default_factory=lambda: PageStatus.BYTES_LOADED.value)
    created_at: datetime = Field(default_factory=datetime.now)

    def summary_created(self):
        self.status = PageStatus.SUMMARY_CREATED.value
    
    def object_persisted(self):
        self.status = PageStatus.OBJECT_PERSISTED.value
    
    def vector_persisted(self):
        self.status = PageStatus.VECTOR_PERSISTED.value

