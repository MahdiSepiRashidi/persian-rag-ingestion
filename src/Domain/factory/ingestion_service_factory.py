from src.domain.service.ingestion_service import IngestionService

class IngestionServiceFactory:
    def create(self, file_type: str) -> IngestionService:
        pass