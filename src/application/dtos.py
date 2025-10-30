from pydantic import BaseModel, Field
from typing import Dict, Any

class UploadDocumentDTO(BaseModel):
    organization_id: str = Field(
    json_schema_extra={"example": "org_123"}
    )
    document_id: str
    file_url: str
    file_name: str
    file_type: str

class RetrieveContentDTO(BaseModel):
    organization_id: str = Field(
    json_schema_extra={"example": "org_123"}
    )
    query: str