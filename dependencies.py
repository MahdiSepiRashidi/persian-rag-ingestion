from src.infrastructure.factory.page_service_factory import PageExtractorFactoryImpl
from src.domain.service.ingestion_service import IngestionService
from src.application.use_cases.ingest_document import IngestDocument
from src.infrastructure.database.minio.object_repository import MinioObjectRepository
from src.infrastructure.database.weaviate.weaviate_vector_page_repository import WeaviateVectorPageRepository
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.infrastructure.database.minio.client import get_minio_client
from src.infrastructure.database.minio.organization_repository import MinioOrganizationRepository
from src.application.use_cases.upload_object import UploadObject
from src.application.use_cases.answer import Answer
from src.infrastructure.service.answer_service.gemma_answer_service import GemmaAnswerService


INGEST_DOCUMENT = None
UPLOAD_OBJECT = None
ANSWER = None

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

def get_upload_object():
    global UPLOAD_OBJECT
    if UPLOAD_OBJECT is not None:
        return UPLOAD_OBJECT
    object_repo = MinioObjectRepository(get_minio_client())
    organization_repo = MinioOrganizationRepository(get_minio_client())
    UPLOAD_OBJECT = UploadObject(object_repo, organization_repo)
    return UPLOAD_OBJECT

def get_answer_use_case():
    global ANSWER
    if ANSWER is not None:
        return ANSWER
    vector_repo = WeaviateVectorPageRepository(get_weaviate_client())
    answer_use_case = Answer(vector_repo, GemmaAnswerService(), MinioObjectRepository(get_minio_client()))
    ANSWER = answer_use_case
    return answer_use_case

def get_vector_page_repository():
    return WeaviateVectorPageRepository(get_weaviate_client())
