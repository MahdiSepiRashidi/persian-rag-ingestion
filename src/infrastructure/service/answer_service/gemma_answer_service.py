from src.domain.service.answer_service import AnswerService
from src.domain.entity.page import Page
from typing import List
import os
from google import genai
from io import BytesIO
from PyPDF2 import PdfReader, PdfWriter  # pip install PyPDF2
import tempfile
from src.application.dtos import AnswerResponse
from src.domain.value_object.object_type import ObjectType
import pandas as pd
class GemmaAnswerService(AnswerService):
    def __init__(self):
        self.genai_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        self.genai_prompt = (
            """You are an expert Analyzer of documents. Only answer in Farsi. the documents are in farsi.
            Your task is to answer user questions by analyzing the document. here is the question: {question}"""
        )
    def _combine_pages_to_pdf_and_upload(self, pages: List[Page]) -> dict:

        writer = PdfWriter()
        for page in pages:
            reader = PdfReader(BytesIO(page.data))
            writer.add_page(reader.pages[0])

        # Write to a temporary file
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp_file:
            writer.write(tmp_file)
            tmp_file_path = tmp_file.name


        return tmp_file_path
    def get_answer(self, pages: List[Page], query: str) -> AnswerResponse:
        # Combine all page.data into one single PDF
        #combined_pdf = self._combine_pages_to_pdf_and_upload(pages)
        # Upload combined PDF file
        uploaded_files = []
        for page in pages:
            if page.object_type == ObjectType.EXCEL:
                page.object_type=ObjectType.CSV
                my_file = BytesIO(page.data)
                df = pd.read_excel(my_file)
                csv_buffer = BytesIO()
                df.to_csv(csv_buffer, index=False, encoding="utf-8-sig")
                page.data = csv_buffer.getvalue()
                
            uploaded_files.append(self.genai_client.files.upload(
                file=BytesIO(page.data),
                config={
                    "mime_type": page.object_type
                }
        ))
        
        

        response = self.genai_client.models.generate_content(
            model="gemma-3-27b-it",
            contents=[
                uploaded_files,
                self.genai_prompt.format(question=query)
            ],
        )
        answer = response.text.replace("\u200c", " ")
        return AnswerResponse(status="answered", answer=answer, page_list = [page.object_id for page in pages])