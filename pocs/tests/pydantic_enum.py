from pydantic import BaseModel, Field, field_validator
from datetime import datetime
import uuid
from enum import Enum

# Example Enums
class FileType(str, Enum):
    PDF = "pdf"
    DOCX = "docx"

class PageStatus(str, Enum):
    BYTES_LOADED = "bytes_loaded"
    SUMMARIZED = "summarized"

class Page(BaseModel):
    internal_id: str = str(uuid.uuid4())
    document_id: str
    pagenum: int
    file_type: FileType
    page_bytes: bytes | None

    summary: str | None = None
    object_id: str | None = None
    status: PageStatus = Field(default_factory=lambda: PageStatus.BYTES_LOADED.value)
    created_at: datetime = Field(default_factory=datetime.now)

    model_config = {
        "populate_by_name": True,
        "use_enum_values": True  # <-- makes model_dump() output enum values
    }
    @property
    def status(self) -> str:
        return self.__dict__['status']

    @status.setter
    def status(self, value: PageStatus | str):
        if isinstance(value, Enum):
            self.__dict__['status'] = value.value
        else:
            self.__dict__['status'] = value
# Create instance
page = Page(document_id="doc1", pagenum=1, file_type=FileType.PDF, page_bytes = b"test", status=PageStatus.SUMMARIZED)
page.status = PageStatus.BYTES_LOADED
# Dump as dict
print(page.model_dump())  # status will be 'bytes_loaded'
