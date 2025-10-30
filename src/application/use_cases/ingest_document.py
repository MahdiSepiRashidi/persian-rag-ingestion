from src.domain.entity.document import Document
from src.application.dtos import UploadDocumentDTO
from src.domain.port.object_content_repository import ObjectContentRepository
from src.domain.factory.ingestion_service_factory import IngestionServiceFactory
from src.domain.port.document_repository import DocumentRepository
from src.domain.port.object_content_repository import ObjectContentRepository
from src.domain.port.vector_content_repository import VectorContentRepository

class IngestDocument:
    def __init__(self, 
    IngestionServiceFactory: IngestionServiceFactory,
    document_repo: DocumentRepository,
    object_content_repo: ObjectContentRepository,
    vector_content_repo: VectorContentRepository):
        self.IngestionServiceFactory = IngestionServiceFactory
        self.document_repo = document_repo
        self.object_content_repo = object_content_repo
        self.vector_content_repo = vector_content_repo


    def execute(self, upload_dto: UploadDocumentDTO) -> None:
        document = Document(
            document_id=upload_dto.document_id,
            organization_id=upload_dto.organization_id,
            file_name=upload_dto.file_name,
            file_type=upload_dto.file_type,
            file_url=upload_dto.file_url,
        )

        ingestion_service = self.IngestionServiceFactory.create(upload_dto.file_type)
        content_list = document.ingest(ingestion_service)
        self.document_repo.create(document)
        self.object_content_repo.create_all(upload_dto.organization_id, content_list)
        self.vector_content_repo.create_all(content_list)
