from typing import List
from src.domain.entity.page import Page

class PageService:
    def extract(self, file_bytes: bytes, document_id: str) -> List[Page]:
        pass

    def summarize(self, page: Page) -> Page:
        pass