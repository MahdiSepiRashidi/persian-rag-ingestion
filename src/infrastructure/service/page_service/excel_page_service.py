from src.domain.service.page_service import PageService
from src.domain.entity.page import Page
from typing import List
import io
import pandas as pd
from src.domain.value_object.object_type import ObjectType
import logging
import time
from google import genai
import os
from openpyxl import load_workbook, Workbook
from copy import copy
from openpyxl.styles import Font, Border, Fill, Alignment
class ExcelPageService(PageService):
    def __init__(self):
        super().__init__()
        self.genai_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        self.ocr_prompt = """You are an expert Data Serializer for a semantic search engine.
        Your job is to convert raw, messy database rows presented in csv into clear natural language narratives.
        The response language should follow the original language of the csv. It might be only Farsi or English or mixture of both.
         Rules for Processing: 
         Context: Use column headers to understand what the value means (e.g., if column is "wt" and value is "50", infer "Weight is 50kg" based on context, or just "Weight is 50").
         Missing Data: If a field is empty, null, nan, or looks like a placeholder (e.g., "-", "N/A"), OMIT IT from the narrative completely. Do not say "The value is missing." Just stay silent on that point.
         Correction: Expand obvious abbreviations (e.g., "bk" $\rightarrow$ "Black", "w/o" $\rightarrow$ "without") if you are confident. Fix encoding errors (e.g., "cafÃ©" $\rightarrow$ "café").
         Output: Return ONLY the final narrative paragraph. Do not include preamble or "Here is the narrative"."""
    
    def extract(self, file_bytes: bytes, document_id: str) -> List[Page]:
        original_wb = load_workbook(io.BytesIO(file_bytes))
        pages = []
        for i, sheet_name in enumerate(original_wb.sheetnames):
            original_sheet = original_wb[sheet_name]
            
            # Create a new workbook for this sheet
            new_wb = Workbook()
            new_wb.remove(new_wb.active)  # remove default sheet
            new_sheet = new_wb.create_sheet(title=sheet_name)

            # Copy values and basic styles
            for row in original_sheet.iter_rows():
                for cell in row:
                    new_cell = new_sheet[cell.coordinate]
                    new_cell.value = cell.value
                    if cell.has_style:
                        if cell.font:
                            new_cell.font = copy(cell.font)
                        if cell.fill:
                            new_cell.fill = copy(cell.fill)
                        if cell.border:
                            new_cell.border = copy(cell.border)
                        if cell.alignment:
                            new_cell.alignment = copy(cell.alignment)
            output_stream = io.BytesIO()
            new_wb.save(output_stream)
            pages.append(Page(
                document_id=document_id,
                pagenum=i+1,
                data=output_stream.getvalue(),
                object_type=ObjectType.EXCEL
            ))


        return pages

    
    def _summarize(self, page: Page) -> Page:
        pass

    def _ocr(self, page: Page, retries: int = 3, backoff: float = 1.0) -> Page:
        """Summarize a page with retry logic for API calls."""
        for attempt in range(1, retries + 1):
            try:
                my_file = io.BytesIO(page.data)
                df = pd.read_excel(my_file)
                csv_buffer = io.BytesIO()
                df.to_csv(csv_buffer, index=False, encoding="utf-8-sig")
                my_file = self.genai_client.files.upload(
                    file=csv_buffer,
                    config={"mime_type": ObjectType.CSV.value}
                )

                response = self.genai_client.models.generate_content(
                    model="gemma-3-27b-it",
                    contents=[my_file, self.ocr_prompt],
                )

                resp = response.text.replace("\u200c", " ")
                page.text = resp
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