from pydantic import BaseModel, Field
from typing import Dict, Any

class UploadDocumentDTO(BaseModel):
    organization_id: str = Field(
    json_schema_extra={"example": "org_123"}
    )
    department: str | None
    file_content: bytes
    file_name: str
    file_type: str


class IngestChunkDTO(BaseModel):
    chunk_id: str
    document_id: str  # ← for fast filtering in Chroma
    text: str
    metadata: Dict[str, Any]

class RetrieveChunksDTO(BaseModel):
    organization_id: str = Field(
    json_schema_extra={"example": "org_123"}
    )
    department: str | None
    query: str