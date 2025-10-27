from abc import ABC, abstractmethod
from typing import List
from src.domain.entity.page import Page
from src.domain.value_object.content.content import Content

class ContentExtractor(ABC):
    @abstractmethod
    def extract(page: Page) -> List[Content]:
        """Extract structured content from text + image"""
        pass
