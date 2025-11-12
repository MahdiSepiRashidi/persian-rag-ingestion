from src.domain.base_domain_model import BaseDomainModel
from src.domain.value_object.object_type import ObjectType
from pydantic import Field

class UploadObjectDTO(BaseDomainModel):

    organization_id: str
    object_name: str
    data: bytes
    object_type: ObjectType
    length: int

class UploadObjectResponse(BaseDomainModel):
    status: str
    object_id: str
    organization_id: str
    presigned_url: str
    object_name: str

class IngestObjectDTO(BaseDomainModel):
    organization_id: str
    object_id: str

class IngestObjectResponse(BaseDomainModel):
    status: str
    object_id: str
    organization_id: str

class RetrievePagesDTO(BaseDomainModel):
    organization_id: str = Field(
    json_schema_extra={"example": "org_123"}
    )
    query: str