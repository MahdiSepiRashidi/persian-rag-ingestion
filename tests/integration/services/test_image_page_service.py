from pathlib import Path

import pytest

from src.infrastructure.service.page_service.image_page_service import ImagePageService

pytestmark = pytest.mark.integration

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"
TEST_PATH = STATIC_DIR / "example.jpg"


def test_image_page_service(tmp_path):
    image_page_service = ImagePageService()
    pages = image_page_service.extract(TEST_PATH.read_bytes(), document_id="test_document_id")

    for page in pages:
        (tmp_path / f"image_page_{page.pagenum}.pdf").write_bytes(page.data)

    assert len(pages) > 0
