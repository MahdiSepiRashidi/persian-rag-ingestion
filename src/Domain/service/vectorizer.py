from abc import ABC, abstractmethod
from typing import List
from src.domain.entity.page import Page
from src.domain.entity.text_chunk import TextChunk

class Vectorizer(ABC):
    @abstractmethod
    def vectorize(self, page: Page) -> List[TextChunk]:
        pass