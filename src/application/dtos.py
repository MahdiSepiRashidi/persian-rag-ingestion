from pydantic import BaseModel, Field
from src.domain.value_object.file_type import FileType


class UploadDocumentDTO(BaseModel):
    organization_id: str = Field(
    json_schema_extra={"example": "org_123"}
    )
    file_bytes: bytes
    file_name: str
    file_type: FileType

class RetrieveContentDTO(BaseModel):
    organization_id: str = Field(
    json_schema_extra={"example": "org_123"}
    )
    query: str