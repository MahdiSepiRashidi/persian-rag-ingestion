from domain.service.page_extractor import PageExtractor
from domain.value_object.page import Page
from typing import List

class DocxFileExtractor(PageExtractor):
    def extract(self, file_url: str) -> List[Page]:
        pass