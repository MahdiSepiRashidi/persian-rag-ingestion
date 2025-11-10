from src.domain.service.page_service import PageService
from src.domain.entity.page import Page
from src.domain.value_object.file_type import FileType
from typing import List
import logging
from io import BytesIO
from PyPDF2 import PdfReader, PdfWriter

class PdfPageService(PageService):
    def extract(self, file_bytes: bytes, document_id: str) -> List[Page]:
        bytesio_file = BytesIO(file_bytes)
        logging.info("document loaded successfully")

        reader = PdfReader(bytesio_file)
        total_pages = len(reader.pages)
        logging.info(f"PDF has {total_pages} pages")

        page_list: List[Page] = []
        for i, page_obj in enumerate(reader.pages):
            writer = PdfWriter()
            writer.add_page(page_obj)  # use add_page() per current API
            buffer = BytesIO()
            writer.write(buffer)
            page_bytes = buffer.getvalue()
            buffer.close()

            page_list.append(Page(
                document_id=document_id,
                pagenum=i+1,
                page_bytes=page_bytes,
                file_type=FileType.PDF
            ))

        logging.info(f"{len(page_list)} pages extracted from document {document_id}")
        return page_list
    def summarize(self, page: Page) -> Page:
        pass