from src.domain.entity.object import Object
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType
from src.domain.value_object.page_status import PageStatus


class FakeIngestionService:
    def __init__(self):
        self.calls = []

    def ingest(self, data, file_type, document_id):
        self.calls.append((data, file_type, document_id))
        return [Page(document_id=document_id, pagenum=1, object_type=file_type, data=b"")]


def test_model_dump_converts_enums_to_values():
    page = Page(
        document_id="doc",
        pagenum=1,
        object_type=ObjectType.PDF,
        data=None,
        status=PageStatus.TEXT_CREATED,
    )

    dumped = page.model_dump()

    assert dumped["status"] == "text_created"
    assert dumped["object_type"] == "application/pdf"


def test_object_ingest_delegates_to_ingestion_service():
    document = Object(
        organization_id="org",
        object_name="doc.pdf",
        object_type=ObjectType.PDF,
        data=b"pdf-bytes",
        length=9,
    )
    ingestion_service = FakeIngestionService()

    pages = document.ingest(ingestion_service)

    assert ingestion_service.calls == [(b"pdf-bytes", ObjectType.PDF, document.object_id)]
    assert len(pages) == 1
