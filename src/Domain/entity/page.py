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
    status: PageStatus = PageStatus.BYTES_LOADED.value
    created_at: datetime = Field(default_factory=datetime.now)

