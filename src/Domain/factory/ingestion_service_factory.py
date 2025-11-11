from src.domain.service.ingestion_service import IngestionService
from src.domain.value_object.object_type import ObjectType

class IngestionServiceFactory:
    def create(self, file_type: ObjectType) -> IngestionService:
        pass