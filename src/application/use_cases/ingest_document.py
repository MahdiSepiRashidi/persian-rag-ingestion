import logging
from pprint import pprint

from src.application.dtos import IngestObjectDTO, IngestObjectResponse
from src.domain.entity.ingestion_job import IngestionJob
from src.domain.entity.object import Object
from src.domain.exception import DocumentIngestionFailed
from src.domain.port.ingestion_job_repository import IngestionJobRepository
from src.domain.port.object_repository import ObjectRepository
from src.domain.port.organization_repository import OrganizationRepository
from src.domain.port.vector_repository import VectorRepository
from src.domain.service.ingestion_service import IngestionService
from src.domain.value_object.document_status import DocumentStatus
from src.domain.value_object.ingestion_job_status import IngestionJobStatus
from src.domain.value_object.page_status import PageStatus


class IngestDocument:
    def __init__(
        self,
        ingestion_service: IngestionService,
        vector_repo: VectorRepository,
        object_repo: ObjectRepository,
        organization_repo: OrganizationRepository,
        ingestion_job_repo: IngestionJobRepository,
    ):
        self.ingestion_service = ingestion_service
        self.vector_repo = vector_repo
        self.object_repo = object_repo
        self.organization_repo = organization_repo
        self.ingestion_job_repo = ingestion_job_repo

    def execute(self, ingest_dto: IngestObjectDTO, job: IngestionJob) -> IngestObjectResponse:

        object = self.object_repo.get_document(ingest_dto.organization_id, ingest_dto.object_id)
        if object.status == DocumentStatus.OBJECT_PERSISTED:
            return IngestObjectResponse(
                status="already ingested",
                object_id=object.object_id,
                organization_id=object.organization_id,
                job_id=job.job_id,
            )

        logging.debug(
            f"Document {object.object_id} fetched:\n{pprint(object.model_dump(exclude='data'))}\n"
        )
        try:
            page_list = object.ingest(self.ingestion_service)
        except Exception as e:
            self.ingestion_job_repo.update(
                job.job_id, IngestionJobStatus.FAILED, message="ingestion failed..."
            )
            raise e
        if all(page.status == PageStatus.TEXT_CREATED for page in page_list):
            object.status = DocumentStatus.INGESTED
        else:
            self.ingestion_job_repo.update(job.job_id, IngestionJobStatus.FAILED)
            raise DocumentIngestionFailed(object.object_id)

        for page in page_list:
            page_object = Object(
                object_id=page.object_id,
                organization_id=object.organization_id,
                object_name=object.object_name + "_page_" + str(page.pagenum),
                data=page.data,
                object_type=page.object_type,
                length=len(page.data),
                parent_object_id=object.object_id,
            )
            self.object_repo.create(page_object)
            page.status = PageStatus.OBJECT_PERSISTED

        if all(page.status == PageStatus.OBJECT_PERSISTED for page in page_list):
            object.status = DocumentStatus.PAGES_PERSISTED
        else:
            for page in page_list:
                self.object_repo.delete(object.organization_id, page.object_id)
            self.ingestion_job_repo.update(job.job_id, IngestionJobStatus.FAILED)
            raise DocumentIngestionFailed(object.object_id)

        for page in page_list:
            self.vector_repo.create(page, object.organization_id)
            page.status = PageStatus.VECTOR_PERSISTED

        if all(page.status == PageStatus.VECTOR_PERSISTED for page in page_list):
            object.status = DocumentStatus.OBJECT_PERSISTED

        else:
            for page in page_list:
                self.vector_repo.delete(page.object_id, object.organization_id)
                self.object_repo.delete(object.organization_id, page.object_id)
            self.ingestion_job_repo.update(job.job_id, IngestionJobStatus.FAILED)
            raise DocumentIngestionFailed(object.object_id)

        self.ingestion_job_repo.update(job.job_id, IngestionJobStatus.DONE)
        return IngestObjectResponse(
            status=object.status,
            object_id=object.object_id,
            organization_id=object.organization_id,
            job_id=job.job_id,
        )

    def create_job(self, dto: IngestObjectDTO) -> IngestionJob:
        try:
            job = self.ingestion_job_repo.create(
                dto.object_id, status=IngestionJobStatus.IN_PROGRESS
            )

        except Exception as e:
            raise e
        return job
