from src.infrastructure.factory.page_extractor_factory import PageExtractorFactoryImpl
from src.domain.service.ingestion_service import IngestionService
from src.application.use_cases.ingest_document import IngestDocument
from src.infrastructure.database.minio.object_repository import MinioObjectRepository
from src.infrastructure.database.weaviate.weaviate_vector_page_repository import WeaviateVectorPageRepository
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.infrastructure.database.minio.client import get_minio_client
from src.infrastructure.database.minio.organization_repository import MinioOrganizationRepository
INGEST_DOCUMENT = None

def get_ingest_document():
    global INGEST_DOCUMENT
    if INGEST_DOCUMENT is not None:
        return INGEST_DOCUMENT
    page_extractor_factory = PageExtractorFactoryImpl()
    ingestion_service = IngestionService(page_extractor_factory)
    object_repo = MinioObjectRepository(get_minio_client())
    vector_repo = WeaviateVectorPageRepository(get_weaviate_client())
    organization_repo = MinioOrganizationRepository(get_minio_client())
    INGEST_DOCUMENT = IngestDocument(
        ingestion_service=ingestion_service,
        object_repo=object_repo,
        vector_repo=vector_repo,
        organization_repo=organization_repo
    )
    return INGEST_DOCUMENT
