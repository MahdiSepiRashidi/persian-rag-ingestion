from typing import List

import pytest

from src.application.dtos import IngestObjectDTO
from src.application.use_cases.ingest_document import IngestDocument
from src.domain.entity.ingestion_job import IngestionJob
from src.domain.entity.object import Object
from src.domain.entity.page import Page
from src.domain.port.ingestion_job_repository import IngestionJobRepository
from src.domain.port.object_repository import ObjectRepository
from src.domain.port.vector_repository import VectorRepository
from src.domain.value_object.document_status import DocumentStatus
from src.domain.value_object.ingestion_job_status import IngestionJobStatus
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus


class FakeIngestionService:
    def __init__(self, pages=None, error=None):
        self.pages = pages or []
        self.error = error
        self.calls = 0

    def ingest(self, data, file_type, document_id):
        self.calls += 1
        if self.error is not None:
            raise self.error
        return self.pages


class FakeObjectRepository(ObjectRepository):
    def __init__(self, document):
        self.document = document
        self.created = []
        self.deleted = []

    def create(self, object: Object) -> str:
        self.created.append(object)
        return object.object_id

    def delete(self, organization_id: str, object_id: str):
        self.deleted.append((organization_id, object_id))

    def get_all(self, organization_id: str):
        return []

    def get_presigned_url(self, organization_id: str, object_id: str):
        return ""

    def get_document(self, organization_id: str, object_id: str) -> Object:
        return self.document

    def get_object_by_id(self, organization_id: str, object_id: str) -> bytes:
        return b""


class FakeVectorRepository(VectorRepository):
    def __init__(self):
        self.created = []
        self.deleted = []

    def create(self, page: Page, organization_id: str) -> None:
        self.created.append(page)

    def get_by_id(self, page_id: str, organization_id: str) -> Page:
        return None

    def get_by_query(self, organization_id: str, query: str) -> List[Page]:
        return []

    def delete(self, page_id: str, organization_id: str) -> None:
        self.deleted.append((page_id, organization_id))

    def delete_by_parent_id(self, parent_id: str, organization_id: str):
        pass


class FakeOrganizationRepository:
    def add(self, organization_id: str) -> str:
        return organization_id

    def delete(self, organization_id: str) -> None:
        pass

    def get_all(self) -> List[str]:
        return []

    def exists(self, organization_id: str) -> bool:
        return True


class FakeIngestionJobRepository(IngestionJobRepository):
    def __init__(self):
        self.created = []
        self.updates = []

    def create(self, object_id, status=IngestionJobStatus.LISTED, message=None):
        job = IngestionJob(object_id=object_id, status=status, message=message)
        self.created.append(job)
        return job

    def get(self, job_id):
        return None

    def update(self, job_id, status, message=None):
        self.updates.append((job_id, status, message))


def make_document(status=DocumentStatus.BYTES_LOADED):
    return Object(
        organization_id="org",
        object_name="doc.pdf",
        object_type=ObjectType.PDF,
        data=b"pdf",
        length=3,
        status=status,
    )


def make_pages():
    return [
        Page(
            document_id="doc",
            pagenum=1,
            object_type=ObjectType.PDF,
            data=b"page-1",
            text="page 1 text",
            status=PageStatus.TEXT_CREATED,
        ),
        Page(
            document_id="doc",
            pagenum=2,
            object_type=ObjectType.PDF,
            data=b"page-2",
            text="page 2 text",
            status=PageStatus.TEXT_CREATED,
        ),
    ]


def build_use_case(document, ingestion_service):
    object_repo = FakeObjectRepository(document)
    vector_repo = FakeVectorRepository()
    job_repo = FakeIngestionJobRepository()
    use_case = IngestDocument(
        ingestion_service=ingestion_service,
        vector_repo=vector_repo,
        object_repo=object_repo,
        organization_repo=FakeOrganizationRepository(),
        ingestion_job_repo=job_repo,
    )
    return use_case, object_repo, vector_repo, job_repo


def test_execute_happy_path():
    document = make_document()
    use_case, object_repo, vector_repo, job_repo = build_use_case(
        document, FakeIngestionService(make_pages())
    )
    job = IngestionJob(object_id=document.object_id)

    response = use_case.execute(
        IngestObjectDTO(organization_id="org", object_id=document.object_id), job
    )

    assert response.status == DocumentStatus.OBJECT_PERSISTED.value
    assert len(object_repo.created) == 2
    assert len(vector_repo.created) == 2
    assert job_repo.updates[-1][1] == IngestionJobStatus.DONE


def test_execute_already_ingested_short_circuits():
    document = make_document(status=DocumentStatus.OBJECT_PERSISTED)
    ingestion_service = FakeIngestionService(make_pages())
    use_case, object_repo, vector_repo, job_repo = build_use_case(document, ingestion_service)
    job = IngestionJob(object_id=document.object_id)

    response = use_case.execute(
        IngestObjectDTO(organization_id="org", object_id=document.object_id), job
    )

    assert response.status == "already ingested"
    assert ingestion_service.calls == 0
    assert object_repo.created == []
    assert vector_repo.created == []
    assert job_repo.updates == []


def test_execute_marks_job_failed_on_ingestion_error():
    document = make_document()
    use_case, _, _, job_repo = build_use_case(
        document, FakeIngestionService(error=RuntimeError("boom"))
    )
    job = IngestionJob(object_id=document.object_id)

    with pytest.raises(RuntimeError, match="boom"):
        use_case.execute(IngestObjectDTO(organization_id="org", object_id=document.object_id), job)

    assert job_repo.updates[-1][1] == IngestionJobStatus.FAILED


def test_create_job_marks_in_progress():
    document = make_document()
    use_case, _, _, job_repo = build_use_case(document, FakeIngestionService())

    job = use_case.create_job(IngestObjectDTO(organization_id="org", object_id="abc"))

    assert job.object_id == "abc"
    assert job.status == IngestionJobStatus.IN_PROGRESS
    assert job_repo.created[-1] is job
