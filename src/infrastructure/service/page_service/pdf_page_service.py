from src.domain.service.page_service import PageService
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType
from typing import List
import logging
from io import BytesIO
from PyPDF2 import PdfReader, PdfWriter
from google import genai
import os
import time

class PdfPageService(PageService):
    def __init__(self):
        super().__init__()
        self.genai_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        self.genai_prompt = """You are an expert summarizer of pdf page. Your task is to summarize the page 
        the page is in farsi so focus to understand them accurately.
        The output should be in farsi. try to mention each section of page such as paragraphs, tables, images and charts contents in brief
        """
        self.ocr_prompt ="""
        ### IMPORTANT INSTRUCTIONS:
        Analyze the pdf page and provide a detailed description in farsi, following the structured steps below.
        Include all requested information clearly and comprehensively.
        ### GUIDELINES:
        1. Title:
            - Identify and transcribe the main title of the page as it appears.
            - Ensure accuracy.
            - If no title is present, skip this section without including any message.
        2. Subtitle:
            - If present, transcribe subtitles or secondary headings.
            - If multiple subtitles are found, list them in order of prominence.
            - If no subtitles exist, skip this step without including any message.
        3. Bullet Points:
            ...
        4. Architecture or Diagrams: 
            ...
        5. Text Content:
            ...
        6. Visual Elements:
            ...
        7. Mathematical or Technical Content:
            ...
        8. Data Accuracy:
            ...
        9. Summary:
            ...
        ### IMPORTANT INSTRUCTIONS
        Respond in Farsi, preserving any English words as they appear in the page.
        Do not translate English terms, but adapt contextual phrases into natural Farsi where needed.
        ...
        ### OUTPUT FORMAT:
        You must write a paragraph containing all the sections you found in the page and its content.
        It must be fluid and comprehensible.
        ...
        """

    def extract(self, file_bytes: bytes, document_id: str) -> List[Page]:
        bytesio_file = BytesIO(file_bytes)
        logging.info("document loaded successfully")

        reader = PdfReader(bytesio_file)
        total_pages = len(reader.pages)
        logging.info(f"PDF has {total_pages} pages")

        page_list: List[Page] = []
        for i, page_obj in enumerate(reader.pages):
            writer = PdfWriter()
            writer.add_page(page_obj)
            buffer = BytesIO()
            writer.write(buffer)
            page_bytes = buffer.getvalue()
            buffer.close()

            page_list.append(Page(
                document_id=document_id,
                pagenum=i+1,
                data=page_bytes,
                object_type=ObjectType.PDF
            ))

        logging.info(f"{len(page_list)} pages extracted from document {document_id}")
        return page_list

    def _summarize(self, page: Page, retries: int = 3, backoff: float = 1.0) -> Page:
        """Summarize a page with retry logic for API calls."""
        for attempt in range(1, retries + 1):
            try:
                my_file = BytesIO(page.data)
                my_file = self.genai_client.files.upload(
                    file=my_file,
                    config={"mime_type": "application/pdf"}
                )

                response = self.genai_client.models.generate_content(
                    model="gemma-3-27b-it",
                    contents=[my_file, self.genai_prompt],
                )

                resp = response.text.replace("\u200c", " ")
                page.summary = resp
                return page

            except Exception as e:
                logging.warning(f"Attempt {attempt} failed with error: {e}")
                if attempt == retries:
                    logging.error(f"All {retries} attempts failed for page {page.pagenum}")
                    raise
                sleep_time = backoff * (2 ** (attempt - 1))  # exponential backoff
                logging.info(f"Retrying in {sleep_time:.1f} seconds...")
                time.sleep(sleep_time)
        
    def _ocr(self, page: Page, retries: int = 3, backoff: float = 1.0) -> Page:
        """Summarize a page with retry logic for API calls."""
        for attempt in range(1, retries + 1):
            try:
                my_file = BytesIO(page.data)
                my_file = self.genai_client.files.upload(
                    file=my_file,
                    config={"mime_type": "application/pdf"}
                )

                response = self.genai_client.models.generate_content(
                    model="gemma-3-27b-it",
                    contents=[my_file, self.ocr_prompt],
                )

                resp = response.text.replace("\u200c", " ")
                page.text = resp
                self.genai_client.files.delete(my_file)
                logging.info("got results from google!")
                return page

            except Exception as e:
                logging.warning(f"Attempt {attempt} failed with error: {e}")
                if attempt == retries:
                    logging.error(f"All {retries} attempts failed for page {page.pagenum}")
                    raise
                sleep_time = backoff * (2 ** (attempt - 1))  # exponential backoff
                logging.info(f"Retrying in {sleep_time:.1f} seconds...")
                time.sleep(sleep_time)

        
