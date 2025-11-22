import logging
from pprint import pprint

from src.domain.entity.object import Object
from src.application.dtos import IngestObjectDTO
from src.domain.service.ingestion_service import IngestionService
from src.domain.port.vector_repository import VectorRepository
from src.domain.port.object_repository import ObjectRepository
from src.domain.value_object.document_status import DocumentStatus
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus
from src.domain.port.organization_repository import OrganizationRepository
from src.domain.exception import DocumentIngestionFailed
from src.application.dtos import IngestObjectResponse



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


    def execute(self, ingest_dto: IngestObjectDTO) -> IngestObjectResponse:
        try:
            object = self.object_repo.get_document(ingest_dto.organization_id, ingest_dto.object_id)
        except Exception as e:
            raise e

        logging.debug(f"Document {object.object_id} fetched:\n{pprint(object.model_dump(exclude="data"))}\n")
        page_list = object.ingest(self.ingestion_service)
        if all(page.status == PageStatus.TEXT_CREATED for page in page_list):
            object.status = DocumentStatus.INGESTED
        else: 
            raise DocumentIngestionFailed(object.object_id)

        for page in page_list:
            page_object = Object(
                object_id=page.object_id,
                organization_id=object.organization_id,
                object_name=object.object_name + "_page_" + str(page.pagenum),
                data=page.data,
                object_type=page.object_type,
                length = len(page.data),
                parent_object_id=object.object_id,
            )
            self.object_repo.create(page_object)
            page.status= PageStatus.OBJECT_PERSISTED

        if all(page.status == PageStatus.OBJECT_PERSISTED for page in page_list):
            object.status = DocumentStatus.PAGES_PERSISTED
        else:
            for page in page_list:
                self.object_repo.delete(object.organization_id, page.object_id)
            raise DocumentIngestionFailed(object.object_id)
        
        for page in page_list:
            self.vector_repo.create(page, object.organization_id)
            page.status= PageStatus.VECTOR_PERSISTED

        if all(page.status == PageStatus.VECTOR_PERSISTED for page in page_list):
            object.status = DocumentStatus.OBJECT_PERSISTED
        else:
            for page in page_list:
                self.vector_repo.delete(page.object_id, object.organization_id)
                self.object_repo.delete(page.object_id, object.organization_id)
            raise DocumentIngestionFailed(object.object_id)
    
        return IngestObjectResponse(
            status=object.status,
            object_id=object.object_id,
            organization_id=object.organization_id,
        )

