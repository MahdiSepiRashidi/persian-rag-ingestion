from src.domain.service.page_service import PageService
from src.domain.entity.page import Page
from src.domain.value_object.object_type import ObjectType
from typing import List
from PIL import Image
import io
from google import genai
import os
from io import BytesIO
import time
import logging
from src.infrastructure.service.page_service.pdf_page_service import PdfPageService
class ImagePageService(PageService):
    def __init__(self):
        super().__init__()
        self.pdf_page_service = PdfPageService()
        self.genai_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        self.ocr_prompt = """
        ### IMPORTANT INSTRUCTIONS:
        Analyze the image and provide a detailed description in farsi, following the structured steps below.
        Include all requested information clearly and comprehensively.
        ### GUIDELINES:
        1. Title:
            - Identify and transcribe the main title of the slide as it appears.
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
        Respond in Farsi, preserving any English words as they appear in the image.
        Do not translate English terms, but adapt contextual phrases into natural Farsi where needed.
        ...
        ### OUTPUT FORMAT:
        You must write a paragraph containing all the sections you found in the image and its content.
        It must be fluid and comprehensible.
        ...
        """
    def extract(self, file_bytes, document_id) -> List[Page]:
        # Step 1: Open the image
        with Image.open(io.BytesIO(file_bytes)) as img:
            # Ensure it's RGB (PDF won't support RGBA)
            img = img.convert("RGB")

            # Step 2: Save image as PDF into a bytes buffer
            pdf_buffer = io.BytesIO()
            img.save(pdf_buffer, format="PDF")
            pdf_bytes = pdf_buffer.getvalue()

        # Step 3: Return as a Page object (like your PNG example)
        return [Page(pagenum=1, data=pdf_bytes, document_id=document_id, object_type=ObjectType.PDF)]
    def _summarize(self, page: Page) -> Page:
        return self.pdf_page_service._summarize(page)

    def _ocr(self, page: Page, retries: int = 3, backoff: float = 1.0) -> Page:
        """Summarize a page with retry logic for API calls."""
        return self.pdf_page_service._ocr(page, retries, backoff)
