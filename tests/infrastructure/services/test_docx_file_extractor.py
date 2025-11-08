from src.infrastructure.services.docx_file_extractor import DocxFileExtractor

TEST_PATH = r"tests\static\example.docx"

def test_docx_file_extractor():
    docx_file_extractor = DocxFileExtractor()
    pages = docx_file_extractor.extract(TEST_PATH)
    for page in pages:
        with open(f"tests/static/output/docx_page_{pages.index(page)}.png", "wb") as f:
            f.write(page.image)
    
    assert len(pages) > 0
