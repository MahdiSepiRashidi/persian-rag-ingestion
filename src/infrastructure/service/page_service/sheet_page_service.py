from src.domain.service.page_service import PageService
from src.domain.entity.page import Page
from typing import List, Dict, Any
from src.infrastructure.utils.file_loader import load_bytes
from io import BytesIO
import pandas as pd
import openpyxl

class SheetPageService(PageService):
    def extract(self, file_url: str) -> List[Page]:
        trad_parsing = self._traditional_parsing(file_url)

        # bytes_file = load_bytes(file_url)
        # buffer = BytesIO(bytes_file)
        # df = pd.read_csv(buffer)
        # df_json = df.to_json(orient="records", force_ascii=False)
        # df_dict = df.to_dict(orient="records")
        print()
    
    def summarize(self, page: Page) -> Page:
        pass

    def _traditional_parsing(self, file_path: str) -> Dict[str, Any]:
        """
        Advanced traditional parsing with multiple strategies
        """
        workbook = openpyxl.load_workbook(file_path, data_only=True)
        results = {}