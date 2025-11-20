from src.infrastructure.service.page_service.sheet_page_service import SheetPageService

TEST_PATH = r"tests\static\example.xlsx"

def test_sheet_page_extractor_service():
    pdf_page_service = SheetPageService()
    file_bytes = open(TEST_PATH, "rb").read()
    pages = pdf_page_service.extract(file_bytes, document_id="test_document_id")

    for page in pages:
        with open(f"tests/static/output/pdf_page_{page.pagenum}.csv", "wb") as f:
            f.write(page.data)
    
    assert len(pages) > 0

def test_sheet_page_ocr_service():
    pdf_page_service = SheetPageService()
    file_bytes = open(TEST_PATH, "rb").read()
    pages = pdf_page_service.extract(file_bytes, document_id="test_document_id")
    for page in pages: 
        page = pdf_page_service.ocr(page)
    
    for page in pages:
        with open(f"tests/static/output/pdf_page_{page.pagenum}.csv", "wb") as f:
            f.write(page.data)
    
    assert len(pages) > 0