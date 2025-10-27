from abc import ABC, abstractmethod
from typing import List
from src.domain.entity.page import Page
from src.domain.entity.text_chunk import TextChunk

class Embedder(ABC):
    @abstractmethod
    def page_embedder(self, page: Page) -> List[TextChunk]:
        pass

    @abstractmethod
    def query_embedder(self, query: str) -> List[float]:
        pass