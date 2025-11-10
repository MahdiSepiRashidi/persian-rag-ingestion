from src.infrastructure.service.page_service.image_page_service import ImagePageService

TEST_PATH = r"tests\static\example.jpg"

def test_image_page_service():
    file_bytes = open(TEST_PATH, "rb").read()
    image_page_service = ImagePageService()
    pages = image_page_service.extract(file_bytes, document_id="test_document_id")
    for page in pages:
        with open(f"tests/static/output/image_page_{page.pagenum}.png", "wb") as f:
            f.write(page.page_bytes)
    
    assert len(pages) > 0
