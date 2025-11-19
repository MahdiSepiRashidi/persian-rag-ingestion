from src.infrastructure.service.page_service.pdf_page_service import PdfPageService
from src.domain.entity.page import Page

TEST_PATH = r"tests\static\example.pdf"

def test_pdf_page_extractor_service():
    pdf_page_service = PdfPageService()
    file_bytes = open(TEST_PATH, "rb").read()
    pages = pdf_page_service.extract(file_bytes, document_id="test_document_id")

    for page in pages:
        with open(f"tests/static/output/pdf_page_{page.pagenum}.pdf", "wb") as f:
            f.write(page.data)
    
    assert len(pages) > 0

def test_pdf_page_summarizer_service(pdf_page: Page):
    pdf_page_service = PdfPageService()
    page = pdf_page_service.summarize(pdf_page)
    with open("tests/static/output/pdf_summary.txt", "w", encoding="utf-8") as f:
        f.write(page.summary)
    assert page.summary is not None

def test_pdf_page_ocr_service(pdf_page: Page):
    pdf_page_service = PdfPageService()
    page = pdf_page_service.ocr(pdf_page)
    with open("tests/static/output/pdf_text.txt", "w", encoding="utf-8") as f:
        f.write(page.text)
    assert page.text is not None
