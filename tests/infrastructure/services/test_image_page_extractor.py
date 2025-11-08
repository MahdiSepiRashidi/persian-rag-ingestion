from src.infrastructure.services.image_page_extractor import ImagePageExtractor

TEST_PATH = r"tests\static\example.jpg"

def test_image_page_extractor():
    image_page_extractor = ImagePageExtractor()
    pages = image_page_extractor.extract(TEST_PATH)
    for page in pages:
        with open(f"tests/static/output/image_page_{pages.index(page)}.png", "wb") as f:
            f.write(page.image)
    
    assert len(pages) > 0
