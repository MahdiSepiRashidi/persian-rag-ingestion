from src.domain.service.page_extractor import PageExtractor
from src.domain.value_object.page import Page
from typing import List
import tempfile
import logging
import subprocess
from docx2pdf import convert
from pathlib import Path
from src.infrastructure.utils.file_loader import load_bytes
from .pdf_page_extractor import PdfPageExtractor
# load document
class DocxFileExtractor(PageExtractor):
    def extract(self, file_url: str) -> List[Page]:
        # Step 1: Load DOCX bytes
        file_bytes = load_bytes(file_url)
        soffice_path = r"C:\Program Files\LibreOffice\program\soffice.exe"
        # Step 2: Save to a temporary DOCX file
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

        # Step 4: Convert PDF → PNG images
        pdf_page_extractor = PdfPageExtractor()
        pages = pdf_page_extractor.extract(str(pdf_path))
        return pages
