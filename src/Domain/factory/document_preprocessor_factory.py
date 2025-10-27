from abc import ABC, abstractmethod
from src.domain.service.document_preprocessor import DocumentPreprocessor

class DocumentPreprocessorFactory(ABC):
    @abstractmethod
    def create(self, file_type: str) -> DocumentPreprocessor:
        pass
    