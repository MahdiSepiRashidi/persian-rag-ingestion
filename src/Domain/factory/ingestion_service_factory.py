from src.domain.service.ingestion_service import IngestionService
from src.domain.value_object.file_type import FileType

class IngestionServiceFactory:
    def create(self, file_type: FileType) -> IngestionService:
        pass