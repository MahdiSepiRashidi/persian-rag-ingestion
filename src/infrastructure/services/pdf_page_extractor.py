from src.domain.service.page_extractor import PageExtractor
from src.domain.value_object.page import Page
from typing import List
from src.infrastructure.utils.file_loader import load_bytes
import logging
from io import BytesIO
from pdf2image import convert_from_bytes


class PdfPageExtractor(PageExtractor):
    def extract(self, file_url: str) -> List[Page]:
        bytes_file = load_bytes(file_url)
        bytesio_file = BytesIO(bytes_file)
        logging.info(f"{file_url} loaded successfully")
        page_list: List[Page] = []

        # pdfplumber needs a file-like object, wrap bytes in BytesIO
        images = convert_from_bytes(
            bytes_file,
            dpi=300,            # Recommended DPI for OCR
            fmt="png",          # Output format
        )

        for i, pil_image in enumerate(images, start=1):
            buf = BytesIO()
            pil_image.save(buf, format="PNG")
            page_list.append(Page(pagenum=i, image=buf.getvalue()))
            buf.close()

        logging.info(f"{len(page_list)} pages extracted from {file_url}")
        return page_list

        
