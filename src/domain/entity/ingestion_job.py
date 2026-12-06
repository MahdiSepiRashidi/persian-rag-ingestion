import uuid

from pydantic import Field

from src.domain.base_domain_model import BaseDomainModel
from src.domain.value_object.ingestion_job_status import IngestionJobStatus


class IngestionJob(BaseDomainModel):
    job_id: uuid.UUID = Field(default_factory=lambda: uuid.uuid4())
    object_id: str
    status: IngestionJobStatus = IngestionJobStatus.LISTED
    message: str | None = None
