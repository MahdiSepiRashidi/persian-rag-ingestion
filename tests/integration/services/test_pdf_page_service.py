import pytest

from src.domain.entity.page import Page
from src.infrastructure.service.page_service.pdf_page_service import PdfPageService

pytestmark = pytest.mark.integration


def test_pdf_page_extractor_service(tmp_path, pdf_bytes: bytes):
    pdf_page_service = PdfPageService()
    pages = pdf_page_service.extract(pdf_bytes, document_id="test_document_id")

    for page in pages:
        (tmp_path / f"pdf_page_{page.pagenum}.pdf").write_bytes(page.data)

    assert len(pages) > 0


def test_pdf_page_summarizer_service(tmp_path, pdf_page: Page):
    pdf_page_service = PdfPageService()
    page = pdf_page_service.summarize(pdf_page)
    (tmp_path / "pdf_summary.txt").write_text(page.summary, encoding="utf-8")
    assert page.summary is not None


def test_pdf_page_ocr_service(tmp_path, pdf_page: Page):
    pdf_page_service = PdfPageService()
    page = pdf_page_service.ocr(pdf_page)
    (tmp_path / "pdf_text.txt").write_text(page.text, encoding="utf-8")
    assert page.text is not None
