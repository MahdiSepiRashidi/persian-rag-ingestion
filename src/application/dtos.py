from typing import List
from uuid import UUID

from src.domain.base_domain_model import BaseDomainModel


class PostObjectResponse(BaseDomainModel):
    status: str
    object_id: str
    organization_id: str
    presigned_url: str
    object_name: str


class DeleteObjectResponse(BaseDomainModel):
    status: str
    object_id: str
    organization_id: str


class IngestObjectDTO(BaseDomainModel):
    organization_id: str
    object_id: str


class IngestObjectResponse(BaseDomainModel):
    status: str
    object_id: str
    organization_id: str
    job_id: UUID


class AnswerDTO(BaseDomainModel):
    organization_id: str
    query: str


class AnswerResponse(BaseDomainModel):
    status: str
    answer: str
    page_list: List[str]
