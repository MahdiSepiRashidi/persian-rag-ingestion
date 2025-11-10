from src.infrastructure.service.page_service.docx_page_service import DocxPageService

TEST_PATH = r"tests\static\example.docx"

def test_docx_page_extractor():
    docx_page_service = DocxPageService()
    file_bytes = open(TEST_PATH, "rb").read()
    pages = docx_page_service.extract(file_bytes, document_id="test_document_id")
    for page in pages:
        with open(f"tests/static/output/docx_page_{pages.index(page)}.pdf", "wb") as f:
            f.write(page.page_bytes)
    
    assert len(pages) > 0
