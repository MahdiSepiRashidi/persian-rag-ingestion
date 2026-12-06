import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import List

from src.domain.entity.page import Page
from src.domain.service.page_service import PageService

from .pdf_page_service import PdfPageService


def find_soffice() -> str:
    configured = os.getenv("LIBREOFFICE_PATH")
    if configured:
        return configured

    discovered = shutil.which("soffice")
    if discovered:
        return discovered

    candidates = [
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
        "/Applications/LibreOffice.app/Contents/MacOS/soffice",
        "/usr/bin/soffice",
        "/usr/local/bin/soffice",
        "/snap/bin/libreoffice.soffice",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate

    raise RuntimeError(
        "LibreOffice not found. Install it or set LIBREOFFICE_PATH to the soffice executable."
    )


class DocxPageService(PageService):
    def __init__(self):
        super().__init__()
        self.pdf_page_service = PdfPageService()

    def extract(self, file_bytes: bytes, document_id: str) -> List[Page]:
        soffice_path = find_soffice()
        with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp_docx:
            tmp_docx.write(file_bytes)
            docx_path = tmp_docx.name

        # Step 3: Convert DOCX → PDF via LibreOffice
        out_dir = Path(tempfile.gettempdir())
        subprocess.run(
            [
                soffice_path,
                "--headless",
                "--convert-to",
                "pdf",
                docx_path,
                "--outdir",
                str(out_dir),
            ],
            check=True,
        )

        pdf_path = out_dir / (Path(docx_path).stem + ".pdf")
        if not pdf_path.exists():
            raise RuntimeError("LibreOffice conversion failed.")

        with open(pdf_path, "rb") as pdf_file:
            pdf_file_bytes = pdf_file.read()

        # Step 4: Convert PDF → PNG images
        pages = self.pdf_page_service.extract(pdf_file_bytes, document_id)
        return pages

    def _summarize(self, page: Page) -> Page:
        return self.pdf_page_service._summarize(page)

    def _ocr(self, page: Page) -> Page:
        return self.pdf_page_service._ocr(page)
