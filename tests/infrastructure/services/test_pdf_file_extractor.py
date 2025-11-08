from src.infrastructure.services.pdf_page_extractor import PdfPageExtractor

TEST_PATH = r"tests\static\example.pdf"

def test_pdf_page_extractor():
    pdf_page_extractor = PdfPageExtractor()
    pages = pdf_page_extractor.extract(TEST_PATH)
    
    import os
    for page in pages:
        with open(f"tests/static/output/pdf_page_{pages.index(page)}.png", "wb") as f:
            f.write(page.image)
    
    assert len(pages) > 0