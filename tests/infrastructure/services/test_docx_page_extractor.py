from src.infrastructure.services.docx_page_extractor import DocxPageExtractor

TEST_PATH = r"tests\static\example.docx"

def test_docx_page_extractor():
    docx_page_extractor = DocxPageExtractor()
    pages = docx_page_extractor.extract(TEST_PATH)
    for page in pages:
        with open(f"tests/static/output/docx_page_{pages.index(page)}.png", "wb") as f:
            f.write(page.image)
    
    assert len(pages) > 0
