from abc import ABC, abstractmethod

from src.domain.entity.ingestion_job import IngestionJob
from src.domain.value_object.ingestion_job_status import IngestionJobStatus


class IngestionJobRepository(ABC):
    @abstractmethod
    def create(
        self,
        object_id: str,
        status: IngestionJobStatus = IngestionJobStatus.LISTED,
        message: str = None,
    ) -> IngestionJob:
        pass

    @abstractmethod
    def get(self, job_id: str) -> IngestionJob:
        pass

    @abstractmethod
    def update(self, job_id: str, status: IngestionJobStatus, message: str = None):
        pass
