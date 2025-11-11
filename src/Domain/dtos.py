from pydantic import BaseModel, Field
from src.domain.value_object.object_type import ObjectType
from src.domain.base_domain_model import BaseDomainModel
from src.domain.value_object.object_type import ObjectType
from pydantic import Field
import uuid

class PersistObjectDTO(BaseDomainModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str
    object_name: str
    data: bytes
    object_type: str
    length: int
    parent_object_id: str|None = None