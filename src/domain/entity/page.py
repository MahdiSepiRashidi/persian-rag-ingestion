import uuid
from datetime import datetime

from pydantic import Field

from src.domain.base_domain_model import BaseDomainModel
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus


class Page(BaseDomainModel):
    object_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    document_id: str
    pagenum: int
    object_type: ObjectType
    data: bytes | None
    summary: str = None
    text: str = None
    status: PageStatus = Field(default_factory=lambda: PageStatus.BYTES_LOADED)
    created_at: datetime = Field(default_factory=datetime.now)
