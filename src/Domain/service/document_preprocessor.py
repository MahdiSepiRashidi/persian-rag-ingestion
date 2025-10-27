from abc import ABC, abstractmethod
from ..entity.document import Document
from ..entity.page import Page


class DocumentPreprocessor(ABC):
    def preprocess(self, document: Document) -> Document:
        pages = []

        for page in document.page_list:
            page = self._preprocess_page(page)
            pages.append(page)
        
        document.add_pages(pages)

        return document

    @abstractmethod
    def _preprocess_page(self, page: Page) -> Page:
        """ extracts image and text from the page"""
        pass