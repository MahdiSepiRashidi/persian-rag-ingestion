from src.domain.service.page_service import PageService
from src.domain.entity.page import Page
from typing import List
import tempfile
import subprocess
from pathlib import Path
from .pdf_page_service import PdfPageService
# load document
class DocxPageService(PageService):
    def __init__(self):
        super().__init__()
        self.pdf_page_service = PdfPageService()
    def extract(self, file_bytes: bytes, document_id: str) -> List[Page]:
        soffice_path = r"C:\Program Files\LibreOffice\program\soffice.exe"
        with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp_docx:
            tmp_docx.write(file_bytes)
            docx_path = tmp_docx.name

        # Step 3: Convert DOCX → PDF via LibreOffice
        out_dir = Path(tempfile.gettempdir())
        subprocess.run([
            soffice_path,
            "--headless",
            "--convert-to", "pdf",
            docx_path,
            "--outdir", str(out_dir)
        ], check=True)

        pdf_path = out_dir / (Path(docx_path).stem + ".pdf")
        if not pdf_path.exists():
            raise RuntimeError("LibreOffice conversion failed.")

        pdf_file_bytes = open(pdf_path, "rb").read()
        # Step 4: Convert PDF → PNG images
        pages = self.pdf_page_service.extract(pdf_file_bytes, document_id)
        return pages

    def _summarize(self, page: Page) -> Page:
        return self.pdf_page_service._summarize(page)
    
    def _ocr(self, page: Page) -> Page:
        return self.pdf_page_service._ocr(page)
