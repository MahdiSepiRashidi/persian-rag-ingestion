from abc import ABC, abstractmethod
from typing import List
from ..entity.text_chunk import TextChunk  # adjust path

class DocumentRepository(ABC):
    @abstractmethod
    def add_chunks(self, chunks: List[TextChunk]) -> None:
        pass

    @abstractmethod
    def get_relevant_chunks(self, query: str, top_k: int) -> List[TextChunk]:
        pass