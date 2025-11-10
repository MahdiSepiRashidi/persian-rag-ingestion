from src.infrastructure.service.page_service.pdf_page_service import PdfPageService

TEST_PATH = r"tests\static\example.pdf"

def test_pdf_page_service():
    pdf_page_extractor = PdfPageService()
    file_bytes = open(TEST_PATH, "rb").read()
    pages = pdf_page_extractor.extract(file_bytes, document_id="test_document_id")

    for page in pages:
        with open(f"tests/static/output/pdf_page_{page.pagenum}.pdf", "wb") as f:
            f.write(page.page_bytes)
    
    assert len(pages) > 0