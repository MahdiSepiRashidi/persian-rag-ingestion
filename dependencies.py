import logging

from src.application.use_cases.answer import Answer
from src.application.use_cases.delete_object import DeleteObject
from src.application.use_cases.ingest_document import IngestDocument
from src.application.use_cases.post_object import PostObject
from src.domain.service.ingestion_service import IngestionService
from src.infrastructure.database.minio.client import get_minio_client
from src.infrastructure.database.minio.object_repository import MinioObjectRepository
from src.infrastructure.database.minio.organization_repository import MinioOrganizationRepository
from src.infrastructure.database.weaviate.client import get_weaviate_client
from src.infrastructure.database.weaviate.weaviate_ingestion_job_repository import (
    WeaviateIngestionJobRepository,
)
from src.infrastructure.database.weaviate.weaviate_vector_page_repository import (
    WeaviateVectorPageRepository,
)
from src.infrastructure.factory.page_service_factory import PageServiceFactoryImpl
from src.infrastructure.service.answer_service.gemma_answer_service import GemmaAnswerService

INGEST_DOCUMENT = None
POST_OBJECT = None
DELETE_OBJECT = None
ANSWER = None
VECTOR_PAGE_REPOSITORY = None
OBJECT_REPOSITORY = None
ORGANIZATION_REPOSITORY = None
INGESTION_JOB_REPOSITORIES = {}


def get_ingest_document():
    global INGEST_DOCUMENT
    if INGEST_DOCUMENT is not None:
        return INGEST_DOCUMENT
    page_service_factory = PageServiceFactoryImpl()
    ingestion_service = IngestionService(page_service_factory)
    object_repo = get_object_repository()
    vector_repo = get_vector_page_repository()
    organization_repo = get_organization_repository()
    INGEST_DOCUMENT = IngestDocument(
        ingestion_service=ingestion_service,
        object_repo=object_repo,
        vector_repo=vector_repo,
        organization_repo=organization_repo,
        ingestion_job_repo=get_ingestion_job_repo(),
    )
    logging.info("Ingest_document use case created...")
    return INGEST_DOCUMENT


def get_post_object():
    global POST_OBJECT
    if POST_OBJECT is not None:
        return POST_OBJECT
    object_repo = get_object_repository()
    organization_repo = get_organization_repository()
    POST_OBJECT = PostObject(object_repo, organization_repo)
    logging.info("Upload_object use case created...")
    return POST_OBJECT


def get_answer_use_case():
    global ANSWER
    if ANSWER is not None:
        return ANSWER
    vector_repo = get_vector_page_repository()
    answer_use_case = Answer(vector_repo, GemmaAnswerService(), get_object_repository())
    ANSWER = answer_use_case
    logging.info("Answer use case created...")
    return answer_use_case


def get_vector_page_repository():
    global VECTOR_PAGE_REPOSITORY
    if VECTOR_PAGE_REPOSITORY is not None:
        return VECTOR_PAGE_REPOSITORY
    VECTOR_PAGE_REPOSITORY = WeaviateVectorPageRepository(get_weaviate_client())
    logging.info("Vector_page_repository created...")
    return VECTOR_PAGE_REPOSITORY


def get_object_repository():
    global OBJECT_REPOSITORY
    if OBJECT_REPOSITORY is not None:
        return OBJECT_REPOSITORY
    OBJECT_REPOSITORY = MinioObjectRepository(get_minio_client())
    logging.info("Object_repository created...")
    return OBJECT_REPOSITORY


def get_organization_repository():
    global ORGANIZATION_REPOSITORY
    if ORGANIZATION_REPOSITORY is not None:
        return ORGANIZATION_REPOSITORY
    ORGANIZATION_REPOSITORY = MinioOrganizationRepository(get_minio_client())
    logging.info("Organization_repository created...")
    return ORGANIZATION_REPOSITORY


def get_delete_object():
    global DELETE_OBJECT
    if DELETE_OBJECT is not None:
        return DELETE_OBJECT
    object_repo = get_object_repository()
    organization_repo = get_organization_repository()
    vector_repo = get_vector_page_repository()
    DELETE_OBJECT = DeleteObject(object_repo, organization_repo, vector_repo)
    logging.info("Delete_object use case created...")
    return DELETE_OBJECT


def get_ingestion_job_repo(name="IngestionJob"):
    if name not in INGESTION_JOB_REPOSITORIES:
        INGESTION_JOB_REPOSITORIES[name] = WeaviateIngestionJobRepository(
            get_weaviate_client(), name
        )
        logging.info(f"Ingestion_job_repository for {name} created...")
    return INGESTION_JOB_REPOSITORIES[name]
