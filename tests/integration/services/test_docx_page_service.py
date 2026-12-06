import os
from pathlib import Path

import pytest

from src.infrastructure.service.page_service.docx_page_service import DocxPageService

pytestmark = pytest.mark.integration


def test_docx_page_extractor(tmp_path):
    docx_fixture = os.getenv("DOCX_FIXTURE")
    if not docx_fixture:
        pytest.skip("Set DOCX_FIXTURE to a local .docx file to run this test")
    docx_path = Path(docx_fixture)
    if not docx_path.exists():
        pytest.skip(f"DOCX fixture not found: {docx_path}")

    docx_page_service = DocxPageService()
    pages = docx_page_service.extract(docx_path.read_bytes(), document_id="test_document_id")

    for page in pages:
        (tmp_path / f"docx_page_{page.pagenum}.pdf").write_bytes(page.data)

    assert len(pages) > 0
