import pytest

from src.domain.entity.page import Page
from src.domain.service.ingestion_service import IngestionService
from src.domain.value_object.object_type import ObjectType


class FakePageService:
    def __init__(self, pages, ocr_error=None):
        self._pages = pages
        self._ocr_error = ocr_error

    def extract(self, data, document_id):
        return self._pages

    def ocr(self, page):
        if self._ocr_error is not None:
            raise self._ocr_error
        page.text = page.text or "text"
        return page


class FakeFactory:
    def __init__(self, service):
        self._service = service

    def create(self, file_type):
        return self._service


def make_pages(texts):
    return [
        Page(document_id="doc", pagenum=i + 1, object_type=ObjectType.PDF, data=b"", text=text)
        for i, text in enumerate(texts)
    ]


def test_add_overlap_uses_original_page_texts():
    service = IngestionService(FakeFactory(FakePageService([])))
    pages = make_pages(["A" * 150, "B" * 150, "C" * 150])

    result = service.add_overlap(pages)

    assert result[0].text == "A" * 150 + "B" * 100
    assert result[1].text == "A" * 100 + "B" * 150 + "C" * 100
    assert result[2].text == "B" * 100 + "C" * 150


def test_add_overlap_returns_single_page_unchanged():
    service = IngestionService(FakeFactory(FakePageService([])))
    pages = make_pages(["only"])

    assert service.add_overlap(pages) == pages
    assert pages[0].text == "only"


def test_ingest_empty_extraction_returns_empty_list():
    service = IngestionService(FakeFactory(FakePageService([])))

    assert service.ingest(b"", ObjectType.PDF, "doc") == []


def test_ingest_applies_overlap():
    pages = make_pages(["first", "second"])
    service = IngestionService(FakeFactory(FakePageService(pages)))

    result = service.ingest(b"", ObjectType.PDF, "doc")

    assert len(result) == 2
    assert result[0].text.startswith("first")
    assert result[1].text.startswith("first")


def test_ingest_propagates_ocr_failure():
    pages = make_pages(["first"])
    service = IngestionService(
        FakeFactory(FakePageService(pages, ocr_error=RuntimeError("ocr failed")))
    )

    with pytest.raises(RuntimeError, match="ocr failed"):
        service.ingest(b"", ObjectType.PDF, "doc")
