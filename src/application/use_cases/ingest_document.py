import logging
from pprint import pprint

from src.domain.entity.document import Document
from src.application.dtos import IngestDocumentDTO
from src.domain.service.ingestion_service import IngestionService
from src.domain.port.vector_repository import VectorRepository
from src.domain.port.object_repository import ObjectRepository
from src.domain.value_object.document_status import DocumentStatus
from src.domain.value_object.page_status import PageStatus
from src.domain.port.organization_repository import OrganizationRepository
from src.domain.exception import OrganizationNotFound
from src.domain.exception import DocumentIngestionFailed

class IngestDocument:
    def __init__(self, 
    ingestion_service: IngestionService,
    vector_repo: VectorRepository,
    object_repo: ObjectRepository,
    organization_repo: OrganizationRepository):
        self.ingestion_service = ingestion_service
        self.vector_repo = vector_repo
        self.object_repo = object_repo
        self.organization_repo = organization_repo


    def execute(self, ingest_dto: IngestDocumentDTO) -> None:
        document = Document(
            organization_id=ingest_dto.organization_id,
            file_name=ingest_dto.file_name,
            file_type=ingest_dto.file_type,
            file_bytes=ingest_dto.file_bytes,
        )
        logging.debug(f"Document {document.internal_id} created:\n{pprint(document.model_dump(exclude="file_bytes"))}\n")
        page_list = document.ingest(self.ingestion_service)
        if all(page.status == PageStatus.SUMMARY_CREATED.value for page in page_list):
            document.status = DocumentStatus.INGESTED.value
        else: 
            raise DocumentIngestionFailed(document.file_name)

        self.organization_repo.add_organization(document.organization_id)
        for page in page_list:
            self.object_repo.create(document.organization_id, page.internal_id,page.file_type, page.page_bytes)
            page.object_persisted()

        if all(page.status == PageStatus.OBJECT_PERSISTED.value for page in page_list):
            document.status = DocumentStatus.PAGES_PERSISTED.value
        else:
            for page in page_list:
                self.object_repo.delete(document.organization_id, page.object_id)
            raise DocumentIngestionFailed(document.file_name)
        
        for page in page_list:
            self.vector_repo.create(page)
            page.vector_persisted()

        if all(page.status == PageStatus.VECTOR_PERSISTED.value for page in page_list):
            self.object_repo.create(document.organization_id, document.internal_id, document.file_type, document.file_bytes)
            document.status = DocumentStatus.OBJECT_PERSISTED.value
        else:
            for page in page_list:
                self.vector_repo.delete(page.internal_id)
                self.object_repo.delete(document.organization_id, page.object_id)
            raise DocumentIngestionFailed(document.file_name)

